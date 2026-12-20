import Foundation; import AVFoundation
for p in CommandLine.arguments.dropFirst() {
  let asset = AVURLAsset(url: URL(fileURLWithPath: p))
  var s = (p as NSString).lastPathComponent + String(format: " dur %.2f", CMTimeGetSeconds(asset.duration))
  for v in asset.tracks(withMediaType: .video) { let t = v.preferredTransform; s += " video \(Int(v.naturalSize.width))x\(Int(v.naturalSize.height)) fps \(v.nominalFrameRate) T[\(t.a),\(t.b),\(t.c),\(t.d)]" }
  s += " audio \(asset.tracks(withMediaType: .audio).count)"
  print(s)
}
