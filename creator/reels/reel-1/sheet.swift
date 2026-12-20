import Foundation; import AVFoundation; import AppKit
// usage: sheet <video> <out.jpg> <step> <cols> <thumbW> [start] [end]
let a = CommandLine.arguments
let asset = AVURLAsset(url: URL(fileURLWithPath: a[1]))
let step = Double(a[3])!, cols = Int(a[4])!, tw = CGFloat(Double(a[5])!)
let dur = CMTimeGetSeconds(asset.duration)
let t0 = a.count > 6 ? Double(a[6])! : 0, t1 = a.count > 7 ? Double(a[7])! : dur
let gen = AVAssetImageGenerator(asset: asset); gen.appliesPreferredTrackTransform = true
gen.requestedTimeToleranceBefore = .zero; gen.requestedTimeToleranceAfter = .zero
gen.maximumSize = CGSize(width: tw * 2, height: tw * 4)
var imgs: [(Double, CGImage)] = []
var t = t0
while t < min(t1, dur - 0.05) { if let cg = try? gen.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) { imgs.append((t, cg)) }; t += step }
guard let f = imgs.first else { exit(1) }
let th = tw * CGFloat(f.1.height) / CGFloat(f.1.width)
let rows = Int(ceil(Double(imgs.count) / Double(cols)))
let W = Int(tw) * cols, H = Int(th) * rows
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: W, pixelsHigh: H, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
NSColor.black.setFill(); NSRect(x: 0, y: 0, width: W, height: H).fill()
for (i, (ts, cg)) in imgs.enumerated() {
  let c = i % cols, r = i / cols
  let rect = NSRect(x: CGFloat(c) * tw, y: CGFloat(H) - CGFloat(r + 1) * th, width: tw, height: th)
  NSImage(cgImage: cg, size: .zero).draw(in: rect)
  let s = NSAttributedString(string: String(format: " %.1f ", ts), attributes: [.font: NSFont.boldSystemFont(ofSize: 20), .foregroundColor: NSColor.yellow, .backgroundColor: NSColor.black])
  s.draw(at: NSPoint(x: rect.minX + 4, y: rect.maxY - 28))
}
NSGraphicsContext.current = nil
try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.8])!.write(to: URL(fileURLWithPath: a[2]))
print(a[2], imgs.count, "frames", W, H)
