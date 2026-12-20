// ck.swift: the checklist flip clip, cut out of the white table and set on the dark crayon backdrop, hands drawn as a crayon sketch.
// usage: ck <video> <bg.png> <outDir> <t0> <t1> [fps]     (renders source frames t0..t1)
import Foundation; import AVFoundation; import CoreImage; import AppKit; import Vision
let a = CommandLine.arguments; let vid = a[1]; let bg = CIImage(contentsOf: URL(fileURLWithPath: a[2]))!; let out = a[3]
let T0 = Double(a[4])!, T1 = Double(a[5])!, FPS = Double(a.count > 6 ? a[6] : "30")!
let cs = CGColorSpace(name: CGColorSpace.sRGB)!; let ctx = CIContext(options: [.workingColorSpace: cs])
let PW: CGFloat = 1080, PH: CGFloat = 840
let CROP = CGRect(x: 500, y: 150, width: 1157, height: 900)   // in the rotated 1920x1080 frame, top-left origin
let g = AVAssetImageGenerator(asset: AVURLAsset(url: URL(fileURLWithPath: vid))); g.appliesPreferredTrackTransform = true; g.requestedTimeToleranceBefore = .zero; g.requestedTimeToleranceAfter = .zero
func norm(_ i: CIImage) -> CIImage { i.transformed(by: CGAffineTransform(translationX: -i.extent.minX, y: -i.extent.minY)) }
let skinK = CIColorKernel(source: "kernel vec4 k(__sample s){ float l = dot(s.rgb, vec3(0.299,0.587,0.114)); float blue = smoothstep(0.02,0.08,s.b - s.r); float warm = smoothstep(0.03,0.08, s.r - s.b); float m = (1.0 - smoothstep(0.30,0.40,l)) * (1.0 - blue) * warm; float nail = smoothstep(0.15,0.22, s.r - s.g) * (1.0 - blue) * (1.0 - smoothstep(0.45,0.55,l)); return vec4(max(m,nail),max(m,nail),max(m,nail),1.0); }")!
// fill colour for the hands: warm crayon tan with wax grain from the backdrop texture
let tan = CIImage(color: CIColor(red: 0.91, green: 0.79, blue: 0.66))
let ink = CIImage(color: CIColor(red: 0.16, green: 0.15, blue: 0.13))
let cream = CIImage(color: CIColor(red: 0.95, green: 0.92, blue: 0.86))
let noise = CIFilter(name: "CIRandomGenerator")!.outputImage!.applyingGaussianBlur(sigma: 6).applyingFilter("CIColorControls", parameters: [kCIInputContrastKey: 4.0])
func fgMask(_ img: CIImage) -> CIImage? {
  let cg = ctx.createCGImage(img, from: img.extent)!; let h = VNImageRequestHandler(cgImage: cg, options: [:]); let r = VNGenerateForegroundInstanceMaskRequest()
  try? h.perform([r]); guard let o = r.results?.first else { return nil }
  guard let pb = try? o.generateScaledMaskForImage(forInstances: o.allInstances, from: h) else { return nil }
  return CIImage(cvPixelBuffer: pb) }
func a2(_ m: CIImage) -> CIImage { m.applyingFilter("CIMaskToAlpha") }
func over(_ fg: CIImage, _ bgI: CIImage, mask: CIImage) -> CIImage { fg.applyingFilter("CIBlendWithMask", parameters: [kCIInputBackgroundImageKey: bgI, kCIInputMaskImageKey: mask]) }
try? FileManager.default.createDirectory(atPath: out, withIntermediateDirectories: true)
var n = 0
for t in stride(from: T0, to: T1, by: 1.0 / FPS) { autoreleasepool {
  guard let cg = try? g.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) else { return }
  var f = norm(CIImage(cgImage: cg).oriented(.left))
  f = norm(f.cropped(to: CGRect(x: CROP.minX, y: f.extent.height - CROP.minY - CROP.height, width: CROP.width, height: CROP.height)))
  // tame the exposure: the clip is bright; bring paper to cream, keep the blue cover rich
  f = f.applyingFilter("CIExposureAdjust", parameters: [kCIInputEVKey: -0.08]).applyingFilter("CIColorControls", parameters: [kCIInputSaturationKey: 1.05, kCIInputContrastKey: 1.04, kCIInputBrightnessKey: 0.0])
  f = f.applyingFilter("CITemperatureAndTint", parameters: ["inputNeutral": CIVector(x: 6500, y: 0), "inputTargetNeutral": CIVector(x: 6100, y: 0)])
  let ex = f.extent
  let fm = (fgMask(f) ?? CIImage(color: .white).cropped(to: ex)).cropped(to: ex).applyingFilter("CIMorphologyMinimum", parameters: [kCIInputRadiusKey: 2]).cropped(to: ex)
  // the hands: skin colour inside the subject, cleaned up
  var hm = skinK.apply(extent: ex, arguments: [f])!.applyingFilter("CIMultiplyCompositing", parameters: [kCIInputBackgroundImageKey: fm])
  hm = hm.applyingFilter("CIMorphologyMinimum", parameters: [kCIInputRadiusKey: 5]).applyingFilter("CIMorphologyMaximum", parameters: [kCIInputRadiusKey: 11]).applyingFilter("CIMorphologyMinimum", parameters: [kCIInputRadiusKey: 5]).composited(over: CIImage(color: .black)).applyingGaussianBlur(sigma: 1.6).cropped(to: ex)
  // hands become see-through: only a light, slightly wobbly sketched outline plus the main pencil lines inside
  let gray = f.applyingFilter("CIPhotoEffectMono")
  let inv = gray.applyingFilter("CIColorInvert").clampedToExtent().applyingGaussianBlur(sigma: 5).cropped(to: ex)
  let cl01: [String: Any] = ["inputMinComponents": CIVector(x: 0, y: 0, z: 0, w: 0), "inputMaxComponents": CIVector(x: 1, y: 1, z: 1, w: 1)]
  let sk = inv.applyingFilter("CIColorDodgeBlendMode", parameters: [kCIInputBackgroundImageKey: gray]).applyingFilter("CIColorClamp", parameters: cl01)
  // dark pencil lines -> line strength 0..1
  var inner = sk.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: -5, y: 0, z: 0, w: 0), "inputGVector": CIVector(x: -5, y: 0, z: 0, w: 0), "inputBVector": CIVector(x: -5, y: 0, z: 0, w: 0), "inputBiasVector": CIVector(x: 4.1, y: 4.1, z: 4.1, w: 0)]).applyingFilter("CIColorClamp", parameters: cl01)
  let hin = hm.applyingFilter("CIMorphologyMinimum", parameters: [kCIInputRadiusKey: 4]).cropped(to: ex)
  inner = inner.applyingFilter("CIMultiplyCompositing", parameters: [kCIInputBackgroundImageKey: hin]).cropped(to: ex)
  let er = hm.applyingFilter("CIMorphologyMinimum", parameters: [kCIInputRadiusKey: 2.5])
  let edge = hm.applyingFilter("CIDifferenceBlendMode", parameters: [kCIInputBackgroundImageKey: er]).applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: 3, y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: 3, z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: 3, w: 0)]).applyingFilter("CIColorClamp", parameters: cl01).cropped(to: ex)
  var lines = edge.applyingFilter("CIMaximumCompositing", parameters: [kCIInputBackgroundImageKey: inner.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: 0.85, y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: 0.85, z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: 0.85, w: 0)])]).cropped(to: ex)
  lines = lines.applyingFilter("CIDisplacementDistortion", parameters: ["inputDisplacementImage": noise, kCIInputScaleKey: 5.0]).cropped(to: ex)
  // notebook only (hands removed), placed on the backdrop with a soft shadow; then the hand lines in chalky cream
  let nb = fm.applyingFilter("CIMultiplyCompositing", parameters: [kCIInputBackgroundImageKey: hm.applyingFilter("CIColorInvert")]).applyingFilter("CIColorClamp", parameters: cl01).cropped(to: ex)
  let s = PH / ex.height; let w = ex.width * s, ox = (PW - w) / 2
  let tr = CGAffineTransform(scaleX: s, y: s).concatenating(CGAffineTransform(translationX: ox, y: 0))
  let fP = f.transformed(by: tr), nbP = nb.transformed(by: tr), lP = lines.transformed(by: tr)
  let sh = nbP.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputAVector": CIVector(x: 0.55, y: 0, z: 0, w: 0)]).composited(over: CIImage(color: .clear)).applyingGaussianBlur(sigma: 12).transformed(by: CGAffineTransform(translationX: 0, y: -10))
  let panel = CGRect(x: 0, y: 0, width: PW, height: PH)
  var o = bg.cropped(to: panel); o = sh.composited(over: o).cropped(to: panel)
  o = over(fP, o, mask: nbP).cropped(to: panel)
  o = over(cream.cropped(to: panel), o, mask: lP).cropped(to: panel)
  let rep = NSBitmapImageRep(cgImage: ctx.createCGImage(o, from: CGRect(x: 0, y: 0, width: PW, height: PH))!)
  try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.92])!.write(to: URL(fileURLWithPath: String(format: "%@/f%04d.jpg", out, n)))
  n += 1 } }
print("frames", n)
