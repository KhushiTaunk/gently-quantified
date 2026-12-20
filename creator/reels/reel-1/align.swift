// align.swift: register notebook photos so the page sits in the same place every shot (stop motion).
// usage: align <outDir> <refIndex> <cropX> <cropY> <cropW> <cropH> <outW> <outH> files...
// crop rect is in the rotated (ccw) reference image, top-left origin.
import Foundation; import CoreImage; import AppKit
let a = CommandLine.arguments; let outDir = a[1]; let ref = Int(a[2])!
let crop = (Double(a[3])!, Double(a[4])!, Double(a[5])!, Double(a[6])!); let OW = Int(a[7])!, OH = Int(a[8])!
let files = Array(a[9...])
let ctx = CIContext(options: [.workingColorSpace: CGColorSpace(name: CGColorSpace.sRGB)!])
func load(_ p: String) -> CIImage { let i = CIImage(contentsOf: URL(fileURLWithPath: p))!
  let r = i.transformed(by: CGAffineTransform(rotationAngle: .pi / 2)); return r.transformed(by: CGAffineTransform(translationX: -r.extent.minX, y: -r.extent.minY)) }
// corners of the bright page area, in CI coords (bottom-left origin), full res
func corners(_ img: CIImage) -> [CGPoint] {
  let s = 0.25; let small = img.transformed(by: CGAffineTransform(scaleX: s, y: s)); let w = Int(small.extent.width), h = Int(small.extent.height)
  var px = [UInt8](repeating: 0, count: w * h * 4)
  ctx.render(small, toBitmap: &px, rowBytes: w * 4, bounds: CGRect(x: 0, y: 0, width: w, height: h), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
  // luminance histogram + Otsu
  var L = [Double](repeating: 0, count: w * h); var hist = [Double](repeating: 0, count: 256)
  for i in 0..<(w*h) { let v = 0.299*Double(px[i*4]) + 0.587*Double(px[i*4+1]) + 0.114*Double(px[i*4+2]); L[i] = v; hist[Int(v)] += 1 }
  let tot = Double(w*h); var sum = 0.0; for i in 0..<256 { sum += Double(i)*hist[i] }
  var sB = 0.0, wB = 0.0, best = 0.0, T = 128; var med = 0; do { var c = 0.0; for i in 0..<256 { c += hist[i]; if c >= tot/2 { med = i; break } } }; let FIXT = Int(ProcessInfo.processInfo.environment["T"] ?? "0")!
  for t in 0..<256 { wB += hist[t]; if wB == 0 { continue }; let wF = tot - wB; if wF == 0 { break }; sB += Double(t)*hist[t]
    let mB = sB/wB, mF = (sum-sB)/wF, v = wB*wF*(mB-mF)*(mB-mF); if v > best { best = v; T = t } }
  T = med + 10; if FIXT > 0 { T = FIXT }
  do { var c = 0.0; var ps: [Int] = []; for i in 0..<256 { c += hist[i]; for q in [0.1,0.5,0.9,0.99] where c - hist[i] < q*tot && c >= q*tot { ps.append(i) } }; FileHandle.standardError.write("pct \(ps) otsu-ish\n".data(using: .utf8)!) }
  // mask: row-run filter so stray bright specks are ignored (needs 12 bright px in a row)
  var m = [Bool](repeating: false, count: w*h)
  for y in 0..<h { var run = 0; for x in 0..<w { if L[y*w+x] > Double(T) { run += 1 } else { run = 0 }; if run >= 12 { for k in 0..<12 { m[y*w+x-k] = true } } } }
  FileHandle.standardError.write("T \(T) mask \(m.filter{$0}.count) of \(w*h)\n".data(using: .utf8)!)
  if ProcessInfo.processInfo.environment["DUMP"] != nil { var o = [UInt8](repeating: 0, count: w*h*4); for i in 0..<(w*h) { let v: UInt8 = m[i] ? 255 : UInt8(L[i]/3); o[i*4]=v; o[i*4+1]=v; o[i*4+2]=v; o[i*4+3]=255 }
    let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: w, pixelsHigh: h, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: w*4, bitsPerPixel: 32)!
    memcpy(rep.bitmapData!, o, w*h*4); try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "probe/mask.png")) }
  // edges: top (whole spread), bottom (right page only), right edge. lines fitted robustly, all in bitmap px (top-left origin)
  var xs0 = w, xs1 = 0; for i in 0..<(w*h) where m[i] { let x = i % w; xs0 = min(xs0, x); xs1 = max(xs1, x) }
  func fit(_ pts: [(Double, Double)]) -> (Double, Double) { // y = a + b x, iteratively trimmed
    var p = pts; var a = 0.0, b = 0.0
    for _ in 0..<4 { let n = Double(p.count); let mx = p.map{$0.0}.reduce(0,+)/n, my = p.map{$0.1}.reduce(0,+)/n
      var sxy = 0.0, sxx = 0.0; for q in p { sxy += (q.0-mx)*(q.1-my); sxx += (q.0-mx)*(q.0-mx) }; b = sxy/sxx; a = my - b*mx
      let r = p.map { abs($0.1 - (a + b*$0.0)) }.sorted(); let cut = max(1.5, r[Int(Double(r.count)*0.6)] * 2); p = p.filter { abs($0.1 - (a + b*$0.0)) <= cut } }
    return (a, b) }
  let span = Double(xs1 - xs0)
  var top: [(Double, Double)] = [], bot: [(Double, Double)] = [], rgt: [(Double, Double)] = []
  for x in stride(from: xs0 + Int(span*0.06), to: xs1 - Int(span*0.06), by: 1) { var y0 = -1; for y in 0..<h where m[y*w+x] { y0 = y; break }; if y0 >= 0 { top.append((Double(x), Double(y0))) } }
  for x in stride(from: xs0 + Int(span*0.62), to: xs1 - Int(span*0.06), by: 1) { var y1 = -1; for y in stride(from: h-1, through: 0, by: -1) where m[y*w+x] { y1 = y; break }; if y1 >= 0 { bot.append((Double(x), Double(y1))) } }
  let T0 = fit(top), B0 = fit(bot); let xm = Double(xs1) - span*0.25
  let yt = T0.0 + T0.1*xm, yb = B0.0 + B0.1*xm
  for y in stride(from: Int(yt + (yb-yt)*0.1), to: Int(yb - (yb-yt)*0.1), by: 1) { var x1 = -1; for x in stride(from: w-1, through: 0, by: -1) where m[y*w+x] { x1 = x; break }; if x1 >= 0 { rgt.append((Double(y), Double(x1))) } }
  let R0 = fit(rgt) // x = a + b y
  let ang = (atan(T0.1) + atan(B0.1)) / 2, ymid = (yt + yb) / 2, xr = R0.0 + R0.1*ymid
  let H = Double(img.extent.height)
  // return: anchor (right edge at mid height), angle, height; anchor converted to full-res bitmap coords
  return [CGPoint(x: xr / s, y: ymid / s), CGPoint(x: ang, y: (yb - yt) / s), CGPoint(x: H, y: 0)]
}
// least-squares similarity mapping src -> dst
func sim(_ s: [CGPoint], _ d: [CGPoint]) -> CGAffineTransform {
  let n = Double(s.count); let sx = s.map{$0.x}.reduce(0,+)/n, sy = s.map{$0.y}.reduce(0,+)/n, dx = d.map{$0.x}.reduce(0,+)/n, dy = d.map{$0.y}.reduce(0,+)/n
  var A = 0.0, B = 0.0, D = 0.0
  for i in 0..<s.count { let ux = s[i].x-sx, uy = s[i].y-sy, vx = d[i].x-dx, vy = d[i].y-dy; A += ux*vx + uy*vy; B += ux*vy - uy*vx; D += ux*ux + uy*uy }
  let a = A/D, b = B/D // [a -b; b a]
  return CGAffineTransform(a: a, b: b, c: -b, d: a, tx: dx - (a*sx - b*sy), ty: dy - (b*sx + a*sy))
}
let imgs = files.map(load); let cs = imgs.map(corners); let R = cs[ref]
let Href = imgs[ref].extent.height
let rect = CGRect(x: crop.0, y: Href - crop.1 - crop.3, width: crop.2, height: crop.3)
for (i, img) in imgs.enumerated() {
  let Hh = cs[i][2].x, P = cs[i][0], Pr = R[0], sc = R[1].y / cs[i][1].y, d = R[1].x - cs[i][1].x
  // bitmap-space map: move P to origin, rotate by d, scale, move to Pr; then conjugate with the y flip for CI
  var tb = CGAffineTransform(translationX: Pr.x, y: Pr.y).rotated(by: d).scaledBy(x: sc, y: sc).translatedBy(x: -P.x, y: -P.y)
  let F = CGAffineTransform(a: 1, b: 0, c: 0, d: -1, tx: 0, ty: Hh); tb = F.concatenating(tb).concatenating(F); let t = tb
  let ang = d * 180 / .pi
  let out = img.transformed(by: t).cropped(to: rect).transformed(by: CGAffineTransform(translationX: -rect.minX, y: -rect.minY))
    .transformed(by: CGAffineTransform(scaleX: Double(OW)/rect.width, y: Double(OH)/rect.height))
  let rep = NSBitmapImageRep(cgImage: ctx.createCGImage(out, from: CGRect(x: 0, y: 0, width: OW, height: OH))!)
  let name = String(format: "%@/p%02d.jpg", outDir, i+1)
  try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.93])!.write(to: URL(fileURLWithPath: name))
  print(name, "P (\(Int(P.x)),\(Int(P.y))) h \(Int(cs[i][1].y)) ang \(String(format: "%.2f", cs[i][1].x*180 / .pi))", String(format: "dx %.0f dy %.0f scale %.3f rot %.2f", t.tx, t.ty, sc, ang))
}
