import Foundation; import AVFoundation
// usage: motion <video>  -> prints per-0.1s motion energy (mean abs diff of 64x? luma) as a compact row list
let a = CommandLine.arguments
let asset = AVURLAsset(url: URL(fileURLWithPath: a[1])); let tr = asset.tracks(withMediaType: .video)[0]
let rd = try! AVAssetReader(asset: asset)
let out = AVAssetReaderTrackOutput(track: tr, outputSettings: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA, kCVPixelBufferWidthKey as String: 192, kCVPixelBufferHeightKey as String: 108])
rd.add(out); rd.startReading()
var prev = [UInt8](); var vals = [(Double, Double)]()
while let sb = out.copyNextSampleBuffer() { let pb = CMSampleBufferGetImageBuffer(sb)!; let t = CMTimeGetSeconds(CMSampleBufferGetPresentationTimeStamp(sb))
  CVPixelBufferLockBaseAddress(pb, .readOnly); let w = CVPixelBufferGetWidth(pb), h = CVPixelBufferGetHeight(pb), bpr = CVPixelBufferGetBytesPerRow(pb)
  let p = CVPixelBufferGetBaseAddress(pb)!.assumingMemoryBound(to: UInt8.self); var cur = [UInt8](repeating: 0, count: w * h)
  for y in 0..<h { for x in 0..<w { cur[y * w + x] = p[y * bpr + x * 4 + 1] } }
  CVPixelBufferUnlockBaseAddress(pb, .readOnly)
  if !prev.isEmpty { var s = 0; for i in 0..<cur.count { s += abs(Int(cur[i]) - Int(prev[i])) }; vals.append((t, Double(s) / Double(cur.count))) }
  prev = cur }
// bucket to 0.1 s
var line = ""; var bt = 0.0; var acc = 0.0; var n = 0
for (t, v) in vals { if t >= bt + 0.1 { line += String(format: "%.1f:%.1f ", bt, n > 0 ? acc / Double(n) : 0); bt += 0.1; acc = 0; n = 0; while t >= bt + 0.1 { bt += 0.1 } }; acc += v; n += 1 }
print(line)
