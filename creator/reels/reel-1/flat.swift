// flat.swift: straighten the notebook photos to a top view (one perspective correction for all, tripod shots)
// usage: flat <outDir> <W> <H> <tlx,tly> <trx,try> <brx,bry> <blx,bly> -- files...   (corners in rotated-ccw px, top-left origin)
import Foundation; import CoreImage; import AppKit
var a = Array(CommandLine.arguments.dropFirst()); let out = a.removeFirst(); let OW = Double(a.removeFirst())!, OH = Double(a.removeFirst())!
var q: [CGPoint] = []; for _ in 0..<4 { let p = a.removeFirst().split(separator: ",").map { Double($0)! }; q.append(CGPoint(x: p[0], y: p[1])) }; a.removeFirst()
let cs = CGColorSpace(name: CGColorSpace.sRGB)!; let ctx = CIContext(options: [.workingColorSpace: cs])
for (i, f) in a.enumerated() {
  let i0 = CIImage(contentsOf: URL(fileURLWithPath: f))!; var r = i0.transformed(by: CGAffineTransform(rotationAngle: .pi / 2)); r = r.transformed(by: CGAffineTransform(translationX: -r.extent.minX, y: -r.extent.minY))
  let H = r.extent.height; let v = { (p: CGPoint) in CIVector(x: p.x, y: H - p.y) }
  var o = r.applyingFilter("CIPerspectiveCorrection", parameters: ["inputTopLeft": v(q[0]), "inputTopRight": v(q[1]), "inputBottomRight": v(q[2]), "inputBottomLeft": v(q[3])])
  o = o.transformed(by: CGAffineTransform(translationX: -o.extent.minX, y: -o.extent.minY)); o = o.transformed(by: CGAffineTransform(scaleX: OW / o.extent.width, y: OH / o.extent.height))
  let rep = NSBitmapImageRep(cgImage: ctx.createCGImage(o, from: CGRect(x: 0, y: 0, width: OW, height: OH))!)
  let name = String(format: "%@/p%02d.jpg", out, i + 1); try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.94])!.write(to: URL(fileURLWithPath: name)); print(name)
}
