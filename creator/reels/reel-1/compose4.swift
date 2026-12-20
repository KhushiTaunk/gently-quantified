import Foundation; import AVFoundation; import CoreImage; import AppKit
// usage: compose <timeline.json> <out.mp4>            full render with audio
//        compose <timeline.json> --stills <dir> t1 t2 ...   preview frames (reel seconds)
let args = CommandLine.arguments
let TL = try! JSONSerialization.jsonObject(with: Data(contentsOf: URL(fileURLWithPath: args[1]))) as! [String: Any]
let W = 1080, H = 1920, FPS: Int32 = 30
let dur = TL["dur"] as! Double, T0 = TL["t0"] as! Double, PANEL = CGFloat(TL["panel"] as! Double)
let seamKeys = (TL["seamKeys"] as! [[Double]]), herCX = CGFloat((TL["herCX"] as? Double) ?? 935)
let layers = TL["layers"] as! [[String: Any]], caps = (TL["captions"] as? [[String: Any]]) ?? [], overlays = (TL["overlays"] as? [[String: Any]]) ?? []
let voicePath = TL["voice"] as! String
let ctx = CIContext(options: [.workingColorSpace: NSNull(), .outputColorSpace: NSNull()])
func D(_ d: [String: Any], _ k: String, _ def: Double = 0) -> Double { (d[k] as? Double) ?? (d[k] as? NSNumber)?.doubleValue ?? def }
func norm(_ i: CIImage) -> CIImage { i.transformed(by: CGAffineTransform(translationX: -i.extent.minX, y: -i.extent.minY)) }
// crop given in top-left coords, returns image of size (w,h) at origin
func cropTL(_ i: CIImage, _ x: CGFloat, _ y: CGFloat, _ w: CGFloat, _ h: CGFloat) -> CIImage {
  let r = CGRect(x: x, y: i.extent.height - y - h, width: w, height: h); return norm(i.cropped(to: r)) }
func fit(_ i: CIImage, _ w: CGFloat, _ h: CGFloat) -> CIImage { let sx = w / i.extent.width, sy = h / i.extent.height
  if abs(sx - 1) < 0.002 && abs(sy - 1) < 0.002 { return i }
  return norm(i.applyingFilter("CILanczosScaleTransform", parameters: [kCIInputScaleKey: sy, kCIInputAspectRatioKey: sx / sy])).cropped(to: CGRect(x: 0, y: 0, width: w, height: h)) }
func place(_ i: CIImage, x: CGFloat, yTop: CGFloat) -> CIImage { i.transformed(by: CGAffineTransform(translationX: x, y: CGFloat(H) - yTop - i.extent.height)) }
var imgCache = [String: CIImage]()
func load(_ p: String) -> CIImage? { if let c = imgCache[p] { return c }; guard let i = CIImage(contentsOf: URL(fileURLWithPath: p)) else { return nil }; if imgCache.count > 60 { imgCache.removeAll() }; imgCache[p] = norm(i); return imgCache[p] }
var gens = [String: AVAssetImageGenerator]()
func gen(_ p: String) -> AVAssetImageGenerator { if let g = gens[p] { return g }; let g = AVAssetImageGenerator(asset: AVURLAsset(url: URL(fileURLWithPath: p))); g.appliesPreferredTrackTransform = true
  g.requestedTimeToleranceBefore = .zero; g.requestedTimeToleranceAfter = .zero; gens[p] = g; return g }
func vframe(_ p: String, _ s: Double) -> CIImage? { guard let cg = try? gen(p).copyCGImage(at: CMTime(seconds: max(0, s), preferredTimescale: 600), actualTime: nil) else { return nil }; return CIImage(cgImage: cg) }
var gainCache = [String: [CGFloat]]()
func autoGain(_ i: CIImage, target: Double) -> [CGFloat] { let sw = 96, sh = Int(96 * i.extent.height / i.extent.width); let small = i.transformed(by: CGAffineTransform(scaleX: CGFloat(sw) / i.extent.width, y: CGFloat(sw) / i.extent.width))
  var buf = [UInt8](repeating: 0, count: sw * sh * 4); ctx.render(small, toBitmap: &buf, rowBytes: sw * 4, bounds: CGRect(x: 0, y: 0, width: sw, height: sh), format: .RGBA8, colorSpace: nil)
  return (0..<3).map { k in var v = [UInt8](); for j in 0..<(sw * sh) { v.append(buf[j * 4 + k]) }; v.sort(); return CGFloat(target / max(Double(v[Int(Double(v.count) * 0.80)]), 70)) } }
func ease(_ u: Double) -> Double { let v = max(0, min(1, u)); return v * v * (3 - 2 * v) }
let PW = CGFloat(W), PH = PANEL
func seamAt(_ t: Double) -> CGFloat { if t <= seamKeys[0][0] { return CGFloat(seamKeys[0][1]) }
  for i in 1..<seamKeys.count where t < seamKeys[i][0] { let a = seamKeys[i-1], b = seamKeys[i]; let u = (t - a[0]) / (b[0] - a[0]); let e = u * u * u * (u * (6 * u - 15) + 10); return CGFloat(a[1] + (b[1] - a[1]) * e) }
  return CGFloat(seamKeys.last![1]) }
let white = CIImage(color: CIColor(red: 1, green: 1, blue: 1))
// skin mask: brown, mid-dark, warm pixels (hands); paper, table and the blue cover stay out
let skinK = CIColorKernel(source: "kernel vec4 k(__sample s){ float rb = s.r - s.b; float l = dot(s.rgb, vec3(0.299,0.587,0.114)); float m = smoothstep(0.10,0.20,rb) * (1.0 - smoothstep(0.62,0.74,l)) * step(s.b, s.g + 0.02); return vec4(m,m,m,1.0); }")!
func topPanel(_ t: Double) -> CIImage { var L: [String: Any]? = nil
  for l in layers where t >= D(l, "t0") - 1e-6 && t < D(l, "t1") - 1e-6 { L = l }
  guard let l = L else { return CIImage(color: CIColor(red: 1, green: 1, blue: 1)).cropped(to: CGRect(x: 0, y: 0, width: PW, height: PH)) }
  let t0 = D(l, "t0"), t1 = D(l, "t1"), u = (t - t0) / max(1e-6, t1 - t0), type = l["type"] as! String
  var img: CIImage
  switch type {
  case "seq": let fps = D(l, "fps", 30); var idx: Int
    if l["s0"] != nil { idx = Int(((D(l, "s0") + (D(l, "s1") - D(l, "s0")) * u) * fps).rounded()) } else { idx = Int(D(l, "start")) + Int(((t - t0) * fps).rounded()) }
    let n = min(max(idx, 0), Int(D(l, "last", 1e9)))
    let fr = load(String(format: "%@/f%04d.jpg", l["dir"] as! String, n)) ?? white.cropped(to: CGRect(x: 0, y: 0, width: PW, height: PH))
    let mode = (l["mode"] as? String) ?? "fill"
    if mode == "contain" { let sc = min(PH / fr.extent.height, PW / fr.extent.width); let f2 = fit(fr, (fr.extent.width * sc).rounded(), (fr.extent.height * sc).rounded())
      img = f2.transformed(by: CGAffineTransform(translationX: ((PW - f2.extent.width) / 2).rounded(), y: ((PH - f2.extent.height) / 2).rounded())).composited(over: white).cropped(to: CGRect(x: 0, y: 0, width: PW, height: PH)) }
    else if mode == "camera" { // ride: follow the cart zoomed in, then pull back to the whole month
      let lt = (t - t0), u2 = min(1.0, lt / D(l, "rt", 2.9)), q0 = D(l, "q0", 0.03), q = q0 + (1 - q0) * (1 - pow(1 - u2, D(l, "qp", 1.6))); let DW = (1180.0 - 44 - 30) / 31
      let cart = (44 + 30.7 * q * DW + DW / 2) / 1180 * Double(fr.extent.width)
      let zin = D(l, "zin", 1.9), z0t = D(l, "zoomOut0", 2.3), z1t = D(l, "zoomOut1", 3.1); let k = ease((lt - z0t) / (z1t - z0t))
      let fw = Double(fr.extent.width), fh = Double(fr.extent.height); let zf = fw / (Double(PW) / Double(PH) * fh) // zoom at which the frame height fills the panel
      let z = zin + (1.0 - zin) * k; var w = fw / z; let h = w * Double(PH) / Double(PW); _ = zf
      let cxF = min(max(cart, w / 2), fw - w / 2), cx = cxF + (fw / 2 - cxF) * k; w = max(w, 1)
      let cy = fh / 2 + D(l, "dy", 0) * (1 - k)
      let canvas = fr.composited(over: white)
      img = fit(norm(canvas.cropped(to: CGRect(x: cx - w / 2, y: fh - cy - h / 2, width: w, height: h))), PW, PH) }
    else { img = fit(fr, PW, PH) }
  case "photo": let src = load(l["path"] as! String)!; let z = D(l, "z0", 1) + (D(l, "z1", 1.05) - D(l, "z0", 1)) * u
    let fx = D(l, "fx0", 0.5) + (D(l, "fx1", D(l, "fx0", 0.5)) - D(l, "fx0", 0.5)) * u, fy = D(l, "fy0", 0.5) + (D(l, "fy1", D(l, "fy0", 0.5)) - D(l, "fy0", 0.5)) * u
    let sw = src.extent.width, sh = src.extent.height; var cw = sw / CGFloat(z), ch = cw * PH / PW; if ch > sh { ch = sh; cw = ch * PW / PH }
    let cx = min(max(CGFloat(fx) * sw - cw / 2, 0), sw - cw), cy = min(max(CGFloat(fy) * sh - ch / 2, 0), sh - ch)
    img = fit(cropTL(src, cx, cy, cw, ch), PW, PH)
  case "video": let s = D(l, "s0") + (D(l, "s1") - D(l, "s0")) * u, p = l["path"] as! String
    var f = vframe(p, s) ?? CIImage(color: .white).cropped(to: CGRect(x: 0, y: 0, width: 1080, height: 1920))
    if (l["rot"] as? String) == "ccw" { f = norm(f.oriented(.left)) }
    let c = (l["crop"] as! [Double]).map { CGFloat($0) }; let c2 = (l["crop1"] as? [Double])?.map { CGFloat($0) } ?? c; let e = CGFloat(ease(u))
    let cr = (0..<4).map { c[$0] + (c2[$0] - c[$0]) * e }
    let bg = f.clampedToExtent().applyingGaussianBlur(sigma: 24); let comp = f.composited(over: bg)
    var out = norm(comp.cropped(to: CGRect(x: cr[0], y: f.extent.height - cr[1] - cr[3], width: cr[2], height: cr[3])))
    let key = (l["id"] as? String) ?? p
    var g: [CGFloat]; if let gg = l["gain"] as? [Double] { g = gg.map { CGFloat($0) } } else { if gainCache[key] == nil { var gf = vframe(p, D(l, "gainAt", D(l, "s0"))) ?? f; if (l["rot"] as? String) == "ccw" { gf = norm(gf.oriented(.left)) }
        gainCache[key] = autoGain(cropTL(gf, c[0], max(0, c[1]), c[2], min(c[3], gf.extent.height)), target: D(l, "target", 236)); FileHandle.standardError.write("gain \(key) \(gainCache[key]!)\n".data(using: .utf8)!) }; g = gainCache[key]! }
    out = out.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: g[0], y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: g[1], z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: g[2], w: 0)])
    out = out.applyingFilter("CIColorControls", parameters: [kCIInputSaturationKey: D(l, "sat", 1.1), kCIInputContrastKey: D(l, "con", 1.04), kCIInputBrightnessKey: D(l, "bright", 0.0)])
    if D(l, "soft") > 0 { let ex = out.extent; let m = skinK.apply(extent: ex, arguments: [out])!.clampedToExtent().applyingGaussianBlur(sigma: 3).cropped(to: ex)
      let bl = out.clampedToExtent().applyingGaussianBlur(sigma: D(l, "soft")).cropped(to: ex)
      out = bl.applyingFilter("CIBlendWithMask", parameters: [kCIInputBackgroundImageKey: out, kCIInputMaskImageKey: m]).cropped(to: ex) }
    img = fit(out, PW, PH)
  default: img = CIImage(color: .white).cropped(to: CGRect(x: 0, y: 0, width: PW, height: PH)) }
  return img }
func frame(_ t: Double, voice: CIImage?) -> CIImage {
  var out = CIImage(color: CIColor(red: 0.07, green: 0.06, blue: 0.05)).cropped(to: CGRect(x: 0, y: 0, width: W, height: H))
  let sm = seamAt(t), hh = CGFloat(H) - sm
  if let v = voice { let sh = v.extent.height, cw = sh * PW / hh; let x = min(max(herCX - cw / 2, 0), v.extent.width - cw)
    out = place(fit(cropTL(v, x, 0, cw, sh), PW, hh), x: 0, yTop: sm).composited(over: out) }
  if sm > 0.5 { out = place(topPanel(t), x: 0, yTop: sm - PH).composited(over: out) }
  for o in overlays where t >= D(o, "t0") - 1e-6 && t < D(o, "t1") - 1e-6 { if let im = load(o["png"] as! String) { let a = min(1, min((t - D(o, "t0")) / 0.3, (D(o, "t1") - t) / 0.2))
      let f = im.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: CGFloat(a), y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: CGFloat(a), z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: CGFloat(a), w: 0), "inputAVector": CIVector(x: 0, y: 0, z: 0, w: CGFloat(a))])
      out = place(f, x: CGFloat(D(o, "x")), yTop: CGFloat(D(o, "y")) + sm - PH).composited(over: out) } }
  for c in caps where t >= D(c, "t0") - 1e-6 && t < D(c, "t1") - 1e-6 { guard let im = load(c["png"] as! String) else { continue }
    let a = CGFloat(max(0, min(1, min((t - D(c, "t0")) / 0.12, (D(c, "t1") - t) / 0.12)))); let LOWC = CGFloat((TL["low"] as? Double) ?? 1590); let cy = c["cy"] != nil ? CGFloat(D(c, "cy")) : sm + (LOWC - sm) * (1 - sm / PANEL)
    let f = im.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: a, y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: a, z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: a, w: 0), "inputAVector": CIVector(x: 0, y: 0, z: 0, w: a)])
    out = place(f, x: ((PW - im.extent.width) / 2).rounded(), yTop: (cy - im.extent.height / 2).rounded()).composited(over: out) }
  return out.cropped(to: CGRect(x: 0, y: 0, width: W, height: H)) }
if args[2] == "--stills" { let dir = args[3]; try? FileManager.default.createDirectory(atPath: dir, withIntermediateDirectories: true)
  for a in args.dropFirst(4) { let t = Double(a)!; let v = vframe(voicePath, T0 + t); let im = frame(t, voice: v)
    let cg = ctx.createCGImage(im, from: im.extent)!; try! NSBitmapImageRep(cgImage: cg).representation(using: .jpeg, properties: [.compressionFactor: 0.85])!.write(to: URL(fileURLWithPath: String(format: "%@/r%06.2f.jpg", dir, t))) }
  exit(0) }
// ---- full render
let outURL = URL(fileURLWithPath: args[2]); let tmp = URL(fileURLWithPath: args[2] + ".video.mp4"); try? FileManager.default.removeItem(at: tmp); try? FileManager.default.removeItem(at: outURL)
let asset = AVURLAsset(url: URL(fileURLWithPath: voicePath)); let vtrack = asset.tracks(withMediaType: .video)[0]
let reader = try! AVAssetReader(asset: asset); reader.timeRange = CMTimeRange(start: CMTime(seconds: max(0, T0 - 0.5), preferredTimescale: 600), duration: CMTime(seconds: dur + 2, preferredTimescale: 600))
let vout = AVAssetReaderTrackOutput(track: vtrack, outputSettings: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA]); reader.add(vout); reader.startReading()
let writer = try! AVAssetWriter(outputURL: tmp, fileType: .mp4)
let vin = AVAssetWriterInput(mediaType: .video, outputSettings: [AVVideoCodecKey: AVVideoCodecType.h264, AVVideoWidthKey: W, AVVideoHeightKey: H,
  AVVideoColorPropertiesKey: [AVVideoColorPrimariesKey: AVVideoColorPrimaries_ITU_R_709_2, AVVideoTransferFunctionKey: AVVideoTransferFunction_ITU_R_709_2, AVVideoYCbCrMatrixKey: AVVideoYCbCrMatrix_ITU_R_709_2],
  AVVideoCompressionPropertiesKey: [AVVideoAverageBitRateKey: 12_000_000, AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel, AVVideoMaxKeyFrameIntervalKey: 60]])
vin.expectsMediaDataInRealTime = false
let adaptor = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput: vin, sourcePixelBufferAttributes: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA, kCVPixelBufferWidthKey as String: W, kCVPixelBufferHeightKey as String: H])
writer.add(vin); writer.startWriting(); writer.startSession(atSourceTime: .zero)
var cur: CIImage? = nil; var next: (Double, CIImage)? = nil
func pull() -> (Double, CIImage)? { guard let sb = vout.copyNextSampleBuffer(), let pb = CMSampleBufferGetImageBuffer(sb) else { return nil }
  // copy the pixels: the reader recycles its buffers
  let ci = CIImage(cvPixelBuffer: pb); let cg = ctx.createCGImage(ci, from: ci.extent)!; return (CMTimeGetSeconds(CMSampleBufferGetPresentationTimeStamp(sb)), CIImage(cgImage: cg)) }
let N = Int((dur * Double(FPS)).rounded()); let start = Date()
for n in 0..<N { autoreleasepool { let t = Double(n) / Double(FPS), ts = T0 + t
  while true { if next == nil { next = pull() }; guard let nx = next else { break }; if nx.0 <= ts + 1e-4 { cur = nx.1; next = nil } else { break } }
  let im = frame(t, voice: cur)
  var pb: CVPixelBuffer?; CVPixelBufferPoolCreatePixelBuffer(nil, adaptor.pixelBufferPool!, &pb)
  ctx.render(im, to: pb!, bounds: CGRect(x: 0, y: 0, width: W, height: H), colorSpace: nil)
  while !vin.isReadyForMoreMediaData { usleep(2000) }
  adaptor.append(pb!, withPresentationTime: CMTime(value: CMTimeValue(n), timescale: FPS))
  if n % 150 == 0 { FileHandle.standardError.write(String(format: "frame %d/%d  %.0fs\n", n, N, Date().timeIntervalSince(start)).data(using: .utf8)!) } } }
vin.markAsFinished(); let sem = DispatchSemaphore(value: 0); writer.finishWriting { sem.signal() }; sem.wait()
// ---- mux her original audio, untouched
let comp = AVMutableComposition(); let vAsset = AVURLAsset(url: tmp)
let cv = comp.addMutableTrack(withMediaType: .video, preferredTrackID: kCMPersistentTrackID_Invalid)!
let vd = vAsset.duration; try! cv.insertTimeRange(CMTimeRange(start: .zero, duration: vd), of: vAsset.tracks(withMediaType: .video)[0], at: .zero)
let ca = comp.addMutableTrack(withMediaType: .audio, preferredTrackID: kCMPersistentTrackID_Invalid)!
try! ca.insertTimeRange(CMTimeRange(start: CMTime(seconds: T0, preferredTimescale: 48000), duration: vd), of: asset.tracks(withMediaType: .audio)[0], at: .zero)
let ex = AVAssetExportSession(asset: comp, presetName: AVAssetExportPresetPassthrough)!; ex.outputURL = outURL; ex.outputFileType = .mp4; ex.shouldOptimizeForNetworkUse = true
if let fi = TL["fadeIn"] as? Double, fi > 0 { _ = fi }
let s2 = DispatchSemaphore(value: 0); ex.exportAsynchronously { s2.signal() }; s2.wait()
print("export", ex.status.rawValue, ex.error?.localizedDescription ?? "ok"); try? FileManager.default.removeItem(at: tmp)
