// reg.swift: stop-motion registration. Finds, for each photo, the similarity transform that puts the notebook outline
// where it sits in the reference photo, by searching for the strongest edges along the reference outline.
// usage: reg <outDir> <cropX> <cropY> <cropW> <cropH> <outW> <outH> <polyX,polyY ...(4 corners, rotated ref px)> -- files...
import Foundation; import CoreImage; import AppKit
var a = Array(CommandLine.arguments.dropFirst()); let outDir = a.removeFirst()
let crop = (Double(a[0])!, Double(a[1])!, Double(a[2])!, Double(a[3])!); let OW = Int(a[4])!, OH = Int(a[5])!; a.removeFirst(6)
var poly: [CGPoint] = []; while a.first != "--" { let p = a.removeFirst().split(separator: ",").map { Double($0)! }; poly.append(CGPoint(x: p[0], y: p[1])) }; a.removeFirst()
let files = a
let cs = CGColorSpace(name: CGColorSpace.sRGB)!; let ctx = CIContext(options: [.workingColorSpace: cs])
func load(_ p: String) -> CIImage { let i = CIImage(contentsOf: URL(fileURLWithPath: p))!
  let r = i.transformed(by: CGAffineTransform(rotationAngle: .pi / 2)); return r.transformed(by: CGAffineTransform(translationX: -r.extent.minX, y: -r.extent.minY)) }
struct G { let w: Int, h: Int, v: [Float]; let tab: Float
  func at(_ x0in: Double, _ y0in: Double) -> Float { let x = min(max(x0in, 0), Double(w) - 1.001), y = min(max(y0in, 0), Double(h) - 1.001)
    let x0 = Int(x), y0 = Int(y), fx = Float(x - Double(x0)), fy = Float(y - Double(y0)), i = y0*w + x0
    return (v[i]*(1-fx) + v[i+1]*fx)*(1-fy) + (v[i+w]*(1-fx) + v[i+w+1]*fx)*fy } }
func grad(_ img: CIImage, _ s: Double) -> G { // bitmap coords, top-left origin
  let small = img.transformed(by: CGAffineTransform(scaleX: s, y: s)); let w = Int(small.extent.width), h = Int(small.extent.height)
  var px = [UInt8](repeating: 0, count: w*h*4); ctx.render(small, toBitmap: &px, rowBytes: w*4, bounds: CGRect(x: 0, y: 0, width: w, height: h), format: .RGBA8, colorSpace: cs)
  var L = [Float](repeating: 0, count: w*h); for i in 0..<(w*h) { L[i] = 0.299*Float(px[i*4]) + 0.587*Float(px[i*4+1]) + 0.114*Float(px[i*4+2]) }
  var M = L
  for _ in 0..<2 { var B = M; for y in 1..<(h-1) { for x in 1..<(w-1) { let i = y*w+x; var t: Float = 0; for dy in -1...1 { for dx in -1...1 { t += M[i+dy*w+dx] } }; B[i] = t/9 } }; M = B }
  let tab = M.sorted()[M.count/2]; return G(w: w, h: h, v: M, tab: tab) }
let C = CGPoint(x: poly.map{$0.x}.reduce(0,+)/4, y: poly.map{$0.y}.reduce(0,+)/4)
let D = 22.0 // full-res px either side of the outline
func band(_ s: Double) -> [CGPoint] { var o: [CGPoint] = [] // pairs: inside, outside
  for k in 0..<4 { let p = poly[k], q = poly[(k+1)%4]; let len = hypot(q.x-p.x, q.y-p.y); let nx = (q.y-p.y)/len, ny = -(q.x-p.x)/len
    let n = Int(len * s * 2); for j in 1..<(n-1) { let u = Double(j)/Double(n); let x = p.x + (q.x-p.x)*u, y = p.y + (q.y-p.y)*u
      o.append(CGPoint(x: (x - nx*D)*s, y: (y - ny*D)*s)); o.append(CGPoint(x: (x + nx*D)*s, y: (y + ny*D)*s)) } }
  return o }
// params: tx, ty (full-res px), th (rad), sc. maps reference point -> image point
func score(_ g: G, _ pts: [CGPoint], _ s: Double, _ tx: Double, _ ty: Double, _ th: Double, _ sc: Double) -> Float {
  let c = cos(th)*sc, sn = sin(th)*sc, cx = C.x*s, cy = C.y*s; var t: Float = 0
  var k = 0; while k < pts.count { var v: [Float] = [0, 0]
    for j in 0..<2 { let p = pts[k+j]; let dx = p.x - cx, dy = p.y - cy; v[j] = g.at(c*dx - sn*dy + cx + tx*s, sn*dx + c*dy + cy + ty*s) }
    t += min(abs(v[0] - v[1]), 22) - min(abs(v[1] - g.tab), 40); k += 2 }; return t }
let ref = load(files[0]); let Href = ref.extent.height
let rect = CGRect(x: crop.0, y: Href - crop.1 - crop.3, width: crop.2, height: crop.3)
for (i, f) in files.enumerated() {
  let img = load(f)
  var best = (Float(-1), 0.0, 0.0, 0.0, 1.0)
  // coarse: 1/8 scale
  do { let s = 0.125, g = grad(img, s), pts = band(s)
    for sc in stride(from: 0.84, through: 1.16, by: 0.02) { for thd in stride(from: -6.0, through: 6.0, by: 0.5) { let th = thd * .pi / 180
      for ty in stride(from: -480.0, through: 480.0, by: 16) { for tx in stride(from: -640.0, through: 640.0, by: 16) {
        let v = score(g, pts, s, tx, ty, th, sc); if v > best.0 { best = (v, tx, ty, th, sc) } } } } } }
  // refine at 1/4 then 1/2
  for (s, dT, sT, dA, sA, dS, sS) in [(0.25, 24.0, 4.0, 0.8, 0.1, 0.03, 0.005), (0.5, 6.0, 1.0, 0.15, 0.025, 0.008, 0.001)] {
    let g = grad(img, s), pts = band(s); let b0 = best; best.0 = -1
    for sc in stride(from: b0.4 - dS, through: b0.4 + dS, by: sS) { for th in stride(from: b0.3 - dA * .pi/180, through: b0.3 + dA * .pi/180, by: sA * .pi/180) {
      for ty in stride(from: b0.2 - dT, through: b0.2 + dT, by: sT) { for tx in stride(from: b0.1 - dT, through: b0.1 + dT, by: sT) {
        let v = score(g, pts, s, tx, ty, th, sc); if v > best.0 { best = (v, tx, ty, th, sc) } } } } } }
  // u: ref -> image (bitmap coords). forward map image -> ref is u^-1. build in bitmap coords then flip to CI.
  let (_, tx, ty, th, sc) = best
  let u = CGAffineTransform(translationX: C.x + tx, y: C.y + ty).rotated(by: th).scaledBy(x: sc, y: sc).translatedBy(x: -C.x, y: -C.y)
  let H = img.extent.height; let F = CGAffineTransform(a: 1, b: 0, c: 0, d: -1, tx: 0, ty: H)
  let t = F.concatenating(u.inverted()).concatenating(F)
  let out = img.transformed(by: t).cropped(to: rect).transformed(by: CGAffineTransform(translationX: -rect.minX, y: -rect.minY))
    .transformed(by: CGAffineTransform(scaleX: Double(OW)/rect.width, y: Double(OH)/rect.height))
  let rep = NSBitmapImageRep(cgImage: ctx.createCGImage(out, from: CGRect(x: 0, y: 0, width: OW, height: OH))!)
  let name = String(format: "%@/p%02d.jpg", outDir, i+1)
  try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.93])!.write(to: URL(fileURLWithPath: name))
  print(name, String(format: "tx %.0f ty %.0f rot %.2f scale %.3f", tx, ty, th*180 / .pi, sc))
}
