// pages2.swift: notebook panel, layout from her mock. The whole straightened spread sits large and a little low,
// right page fully in view, left "how to read" page running off the left edge under a fade; a small inset of the
// spread (dark border, zoomed page outlined orange) is laid over the top-left corner.
// usage: pages2 <bg.png> <outDir> files...   (straightened spreads, 2530x1242)
import Foundation; import CoreImage; import AppKit
let a = CommandLine.arguments; let bg = CIImage(contentsOf: URL(fileURLWithPath: a[1]))!; let out = a[2]
let cs = CGColorSpace(name: CGColorSpace.sRGB)!; let ctx = CIContext(options: [.workingColorSpace: cs])
let PW: CGFloat = 1080, PH: CGFloat = 840, SPINE: CGFloat = 1262
let panel = CGRect(x: 0, y: 0, width: PW, height: PH)
func rr(_ r: CGRect, _ rad: CGFloat, _ c: CIColor = .white) -> CIImage { CIFilter(name: "CIRoundedRectangleGenerator", parameters: ["inputExtent": CIVector(cgRect: r), "inputRadius": rad, "inputColor": c])!.outputImage!.cropped(to: r) }
func scaled(_ i: CIImage, _ s: CGFloat) -> CIImage { let o = i.applyingFilter("CILanczosScaleTransform", parameters: [kCIInputScaleKey: s, kCIInputAspectRatioKey: 1]); return o.transformed(by: CGAffineTransform(translationX: -o.extent.minX, y: -o.extent.minY)) }
func at(_ i: CIImage, _ x: CGFloat, _ yTop: CGFloat) -> CIImage { i.transformed(by: CGAffineTransform(translationX: x - i.extent.minX, y: PH - yTop - i.extent.height - i.extent.minY)) }
func masked(_ i: CIImage, _ m: CIImage) -> CIImage { i.applyingFilter("CIBlendWithAlphaMask", parameters: [kCIInputBackgroundImageKey: CIImage(color: .clear).cropped(to: i.extent), kCIInputMaskImageKey: m.applyingFilter("CIMaskToAlpha")]) }
func shadow(_ img: CIImage, _ blur: Double, _ alpha: CGFloat, _ dy: CGFloat) -> CIImage {
  img.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputAVector": CIVector(x: 0, y: 0, z: 0, w: alpha)])
    .composited(over: CIImage(color: .clear)).applyingGaussianBlur(sigma: blur).transformed(by: CGAffineTransform(translationX: 0, y: -dy)) }
let fadeCol = CIColor(red: 0.110, green: 0.098, blue: 0.086)
for (k, f) in a.dropFirst(3).enumerated() {
  let sp0 = CIImage(contentsOf: URL(fileURLWithPath: f))!; let W = sp0.extent.width, H = sp0.extent.height
  var sp = sp0.cropped(to: CGRect(x: 6, y: 6, width: W - 12, height: H - 12)); sp = sp.transformed(by: CGAffineTransform(translationX: -6, y: -6))
  sp = masked(sp, rr(sp.extent, 30))
  // main spread
  let s: CGFloat = 700 / sp.extent.height; let big = scaled(sp, s)
  let bx = PW - 36 - big.extent.width, by: CGFloat = 104, spineX = bx + (SPINE - 6) * s
  var o = bg.cropped(to: panel)
  o = at(shadow(big, 16, 0.6, 10), bx, by).composited(over: o).cropped(to: panel)
  o = at(big, bx, by).composited(over: o).cropped(to: panel)
  // fade over the left page: strong at the panel edge, gone at the spine
  let fade = CIFilter(name: "CISmoothLinearGradient", parameters: ["inputPoint0": CIVector(x: 0, y: 0), "inputPoint1": CIVector(x: spineX - 6, y: 0),
    "inputColor0": CIColor(red: fadeCol.red, green: fadeCol.green, blue: fadeCol.blue, alpha: 0.93), "inputColor1": CIColor(red: fadeCol.red, green: fadeCol.green, blue: fadeCol.blue, alpha: 0)])!.outputImage!
  let fadePremul = fade.cropped(to: CGRect(x: 0, y: 0, width: spineX, height: PH))
  o = fadePremul.composited(over: o).cropped(to: panel)
  // inset: whole spread with a dark frame, zoomed page outlined
  let iw: CGFloat = 330, si = iw / sp.extent.width; let small = scaled(sp, si); let ih = small.extent.height
  let ix: CGFloat = 30, iy: CGFloat = 28, bw: CGFloat = 6
  let frame = rr(CGRect(x: 0, y: 0, width: iw + 2 * bw, height: ih + 2 * bw), 8, CIColor(red: 0.06, green: 0.055, blue: 0.05))
  o = at(shadow(frame, 10, 0.7, 6), ix - bw, iy - bw).composited(over: o).cropped(to: panel)
  o = at(frame, ix - bw, iy - bw).composited(over: o).cropped(to: panel)
  o = at(small, ix, iy).composited(over: o).cropped(to: panel)
  let ow = (W - SPINE - 6) * si, rx = ix + (SPINE - 6) * si
  let ring = rr(CGRect(x: 0, y: 0, width: ow + 4, height: ih + 4), 4, CIColor(red: 0.878, green: 0.478, blue: 0.071))
  let hole = rr(CGRect(x: 3, y: 3, width: ow - 2, height: ih - 2), 2).composited(over: CIImage(color: .black).cropped(to: ring.extent))
  let ringCut = ring.applyingFilter("CIBlendWithAlphaMask", parameters: [kCIInputBackgroundImageKey: CIImage(color: .clear).cropped(to: ring.extent), kCIInputMaskImageKey: hole.applyingFilter("CIColorInvert").applyingFilter("CIMaskToAlpha")])
  o = at(ringCut, rx - 2, iy - 2).composited(over: o).cropped(to: panel)
  let rep = NSBitmapImageRep(cgImage: ctx.createCGImage(o, from: panel)!)
  let name = String(format: "%@/p%02d.jpg", out, k + 1); try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.93])!.write(to: URL(fileURLWithPath: name)); print(name)
}
