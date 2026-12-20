import Foundation
import Vision
import CoreImage
import AppKit
let args = CommandLine.arguments
let src = URL(fileURLWithPath: args[1]); let outDir = args[2]
guard let ci = CIImage(contentsOf: src) else { fatalError("no image") }
let handler = VNImageRequestHandler(ciImage: ci, options: [:])
let req = VNGenerateForegroundInstanceMaskRequest()
try handler.perform([req])
guard let obs = req.results?.first else { fatalError("no result") }
let ctx = CIContext(); let cs = CGColorSpace(name: CGColorSpace.sRGB)!
print("instances", obs.allInstances.map{$0})
func write(_ set: IndexSet, _ name: String) throws {
  let pb = try obs.generateScaledMaskForImage(forInstances: set, from: handler)
  let m = CIImage(cvPixelBuffer: pb)
  try ctx.writePNGRepresentation(of: m, to: URL(fileURLWithPath: outDir + "/" + name + ".png"), format: .RGBA8, colorSpace: cs)
  print(name, m.extent.size)
}
try write(obs.allInstances, "mask_all")
for i in obs.allInstances { try write(IndexSet(integer: i), "mask_\(i)") }
