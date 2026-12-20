// pages.swift: one 1080x840 panel per notebook spread: zoomed right page on the dark crayon backdrop,
// with a small inset of the whole spread (the right page outlined) so you can see where the zoom sits.
// usage: pages <bg.png> <outDir> files...   (files = straightened spreads, 2530x1242)
import Foundation; import CoreImage; import AppKit
let a = CommandLine.arguments; let bg = CIImage(contentsOf: URL(fileURLWithPath: a[1]))!; let out = a[2]
let cs = CGColorSpace(name: CGColorSpace.sRGB)!; let ctx = CIContext(options: [.workingColorSpace: cs])
let PW: CGFloat = 1080, PH: CGFloat = 840, SPINE: CGFloat = 1262
func rr(_ r: CGRect, _ rad: CGFloat) -> CIImage { CIFilter(name: "CIRoundedRectangleGenerator", parameters: ["inputExtent": CIVector(cgRect: r), "inputRadius": rad, "inputColor": CIColor.white])!.outputImage!.cropped(to: r) }
func scaled(_ i: CIImage, _ s: CGFloat) -> CIImage { let o = i.applyingFilter("CILanczosScaleTransform", parameters: [kCIInputScaleKey: s, kCIInputAspectRatioKey: 1]); return o.transformed(by: CGAffineTransform(translationX: -o.extent.minX, y: -o.extent.minY)) }
func at(_ i: CIImage, _ x: CGFloat, _ yTop: CGFloat) -> CIImage { i.transformed(by: CGAffineTransform(translationX: x - i.extent.minX, y: PH - yTop - i.extent.height - i.extent.minY)) }
func shadow(_ mask: CIImage, _ blur: Double, _ alpha: CGFloat, _ dy: CGFloat) -> CIImage {
  let m = mask.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputAVector": CIVector(x: 0, y: 0, z: 0, w: alpha)])
  return m.composited(over: CIImage(color: .clear)).applyingGaussianBlur(sigma: blur).cropped(to: mask.extent.insetBy(dx: -CGFloat(blur) * 3, dy: -CGFloat(blur) * 3)).transformed(by: CGAffineTransform(translationX: 0, y: -dy)) }
func masked(_ i: CIImage, _ m: CIImage) -> CIImage { i.applyingFilter("CIBlendWithAlphaMask", parameters: [kCIInputBackgroundImageKey: CIImage(color: .clear).cropped(to: i.extent), kCIInputMaskImageKey: m.applyingFilter("CIMaskToAlpha")]) }
for (k, f) in a.dropFirst(3).enumerated() {
  let sp = CIImage(contentsOf: URL(fileURLWithPath: f))!; let W = sp.extent.width, H = sp.extent.height
  // main: the right page, inset 6 px so no table shows at the edges, rounded outer corners
  let pr = CGRect(x: SPINE, y: 6, width: W - SPINE - 6, height: H - 12)
  var page = sp.cropped(to: pr).transformed(by: CGAffineTransform(translationX: -pr.minX, y: -pr.minY))
  var pm = rr(CGRect(x: -60, y: 0, width: pr.width + 60, height: pr.height), 34).cropped(to: CGRect(origin: .zero, size: pr.size))
  page = masked(page, pm); let ms: CGFloat = 712 / pr.height; page = scaled(page, ms); pm = scaled(pm, ms)
  let px = PW - 40 - page.extent.width, py: CGFloat = 40
  // inset: whole spread
  var sprd = sp.cropped(to: CGRect(x: 6, y: 6, width: W - 12, height: H - 12)); sprd = sprd.transformed(by: CGAffineTransform(translationX: -6, y: -6))
  var sm = rr(sprd.extent, 30); sprd = masked(sprd, sm); let s2: CGFloat = 232 / sprd.extent.width; sprd = scaled(sprd, s2); sm = scaled(sm, s2)
  let ix: CGFloat = 32, iy: CGFloat = 40
  // outline of the zoomed page on the inset, in the site orange
  let ox = ix + (SPINE - 6) * s2, ow = (W - SPINE - 6) * s2, oh = sprd.extent.height
  let ring = rr(CGRect(x: 0, y: 0, width: ow + 6, height: oh + 6), 5).applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: 0.878, y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: 0.478, z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: 0.071, w: 0)])
  let hole = rr(CGRect(x: 3, y: 3, width: ow, height: oh), 3)
  let ringOnly = masked(ring, hole.applyingFilter("CIColorInvert").composited(over: CIImage(color: .white).cropped(to: ring.extent)).applyingFilter("CIColorInvert").applyingFilter("CIColorInvert"))
  var o = bg.cropped(to: CGRect(x: 0, y: 0, width: PW, height: PH))
  o = at(shadow(pm, 16, 0.6, 10), px - 48, py - 48).composited(over: o); o = at(page, px, py).composited(over: o)
  o = at(shadow(sm, 8, 0.55, 5), ix - 24, iy - 24).composited(over: o); o = at(sprd, ix, iy).composited(over: o)
  let ringCut = ring.applyingFilter("CIBlendWithAlphaMask", parameters: [kCIInputBackgroundImageKey: CIImage(color: .clear).cropped(to: ring.extent), kCIInputMaskImageKey: hole.composited(over: CIImage(color: .black).cropped(to: ring.extent)).applyingFilter("CIColorInvert").applyingFilter("CIMaskToAlpha")])
  _ = ringOnly
  o = at(ringCut, ox - 3, iy - 3).composited(over: o)
  let rep = NSBitmapImageRep(cgImage: ctx.createCGImage(o, from: CGRect(x: 0, y: 0, width: PW, height: PH))!)
  let name = String(format: "%@/p%02d.jpg", out, k + 1); try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.93])!.write(to: URL(fileURLWithPath: name)); print(name)
}
