// Part 2: captured site frames inside the drawn laptop, Part 2 pill baked in. usage: lap2 <bg.png> <inDir> <outDir> <pill.png> [from]
import Foundation; import CoreImage; import AppKit
let a = CommandLine.arguments, ctx = CIContext(options: [.workingColorSpace: CGColorSpace(name: CGColorSpace.sRGB)!])
let PW: CGFloat = 1080, PH: CGFloat = 920
let bg = CIImage(contentsOf: URL(fileURLWithPath: a[1]))!
let SW: CGFloat = 1030, SH: CGFloat = 714, BZ: CGFloat = 16, BT: CGFloat = 20
let LW = SW + 2 * BZ, LH = SH + BZ + BT, LX = (PW - LW) / 2, LYtop: CGFloat = 104
let baseW: CGFloat = 1074, baseH: CGFloat = 24
// drawn chrome (lid + base) as one image, y measured from the top
func chrome() -> CIImage {
  let im = NSImage(size: NSSize(width: PW, height: PH)); im.lockFocus()
  let fl = { (y: CGFloat, h: CGFloat) -> CGFloat in PH - y - h }
  let shell = NSBezierPath(roundedRect: NSRect(x: LX - 5, y: fl(LYtop - 5, LH + 5), width: LW + 10, height: LH + 5), xRadius: 26, yRadius: 26)
  NSGradient(starting: NSColor(srgbRed: 0.80, green: 0.78, blue: 0.75, alpha: 1), ending: NSColor(srgbRed: 0.58, green: 0.56, blue: 0.54, alpha: 1))!.draw(in: shell, angle: -90)
  NSColor(srgbRed: 0.07, green: 0.065, blue: 0.06, alpha: 1).setFill()
  NSBezierPath(roundedRect: NSRect(x: LX, y: fl(LYtop, LH), width: LW, height: LH), xRadius: 21, yRadius: 21).fill()
  NSColor(srgbRed: 0.22, green: 0.22, blue: 0.23, alpha: 1).setFill()
  NSBezierPath(ovalIn: NSRect(x: PW / 2 - 3.5, y: fl(LYtop + 7, 7), width: 7, height: 7)).fill()
  let by = LYtop + LH, bx = (PW - baseW) / 2
  let base = NSBezierPath(); base.move(to: NSPoint(x: bx + 6, y: fl(by, 0))); base.line(to: NSPoint(x: bx + baseW - 6, y: fl(by, 0)))
  base.curve(to: NSPoint(x: bx + baseW - 40, y: fl(by + baseH, 0)), controlPoint1: NSPoint(x: bx + baseW + 4, y: fl(by + 6, 0)), controlPoint2: NSPoint(x: bx + baseW - 10, y: fl(by + baseH, 0)))
  base.line(to: NSPoint(x: bx + 40, y: fl(by + baseH, 0)))
  base.curve(to: NSPoint(x: bx + 6, y: fl(by, 0)), controlPoint1: NSPoint(x: bx + 10, y: fl(by + baseH, 0)), controlPoint2: NSPoint(x: bx - 4, y: fl(by + 6, 0)))
  NSGradient(starting: NSColor(srgbRed: 0.80, green: 0.78, blue: 0.75, alpha: 1), ending: NSColor(srgbRed: 0.52, green: 0.50, blue: 0.48, alpha: 1))!.draw(in: base, angle: -90)
  NSColor(srgbRed: 0.40, green: 0.39, blue: 0.37, alpha: 1).setFill()
  NSBezierPath(roundedRect: NSRect(x: PW / 2 - 70, y: fl(by, 7), width: 140, height: 7), xRadius: 4, yRadius: 4).fill()
  im.unlockFocus(); let cg = im.cgImage(forProposedRect: nil, context: nil, hints: nil)!; let k = PW / CGFloat(cg.width)
  return CIImage(cgImage: cg).transformed(by: CGAffineTransform(scaleX: k, y: k))
}
let ch = chrome()
// soft shadow from the chrome's alpha
let shadow = ch.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: 0, w: 0), "inputAVector": CIVector(x: 0, y: 0, z: 0, w: 0.6)])
  .composited(over: CIImage(color: .clear)).applyingGaussianBlur(sigma: 18).transformed(by: CGAffineTransform(translationX: 0, y: -14)).cropped(to: bg.extent)
let pill0 = CIImage(contentsOf: URL(fileURLWithPath: a[4]))!
let pill = pill0.transformed(by: CGAffineTransform(translationX: 19, y: PH - 28 - pill0.extent.height))
let under = pill.composited(over: ch.composited(over: shadow.composited(over: bg)))
let from = a.count > 5 ? Int(a[5])! : 0
let files = try! FileManager.default.contentsOfDirectory(atPath: a[2]).filter { $0.hasSuffix(".jpg") }.sorted()
try? FileManager.default.createDirectory(atPath: a[3], withIntermediateDirectories: true)
let sx = LX + BZ, sy = PH - (LYtop + BT) - SH
let mask = CIImage(color: .white).cropped(to: CGRect(x: sx, y: sy, width: SW, height: SH))
for (i, f) in files.enumerated() where i >= from {
  var s = CIImage(contentsOf: URL(fileURLWithPath: a[2] + "/" + f))!
  let k = SW / s.extent.width; s = s.applyingFilter("CILanczosScaleTransform", parameters: ["inputScale": k, "inputAspectRatio": 1.0])
  s = s.transformed(by: CGAffineTransform(translationX: sx - s.extent.minX, y: sy + SH - s.extent.height - s.extent.minY)).cropped(to: mask.extent)
  // a faint glass sheen across the top-left of the screen
  let sheen = CIFilter(name: "CILinearGradient", parameters: ["inputPoint0": CIVector(x: sx, y: sy + SH), "inputColor0": CIColor(red: 1, green: 1, blue: 1, alpha: 0.05), "inputPoint1": CIVector(x: sx + SW * 0.5, y: sy + SH * 0.3), "inputColor1": CIColor(red: 1, green: 1, blue: 1, alpha: 0)])!.outputImage!.cropped(to: mask.extent)
  let out = sheen.composited(over: s).composited(over: under).cropped(to: CGRect(x: 0, y: 0, width: PW, height: PH))
  try! ctx.writeJPEGRepresentation(of: out, to: URL(fileURLWithPath: a[3] + String(format: "/f%04d.jpg", Int(f.dropFirst(1).dropLast(4))!)), colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!, options: [kCGImageDestinationLossyCompressionQuality as CIImageRepresentationOption: 0.93])
}
print("lap", files.count)
