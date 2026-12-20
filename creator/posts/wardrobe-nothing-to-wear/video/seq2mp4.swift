// Image sequence -> H.264 MP4 (no audio). usage: seq2mp4 <framesDir> <out.mp4> <fps> <count> [loops=1]
import AVFoundation
import CoreImage
import Foundation
let a = CommandLine.arguments
let dir = a[1], out = URL(fileURLWithPath: a[2]), fps = Int32(a[3])!, count = Int(a[4])!, loops = a.count > 5 ? Int(a[5])! : 1
try? FileManager.default.removeItem(at: out)
func load(_ n: Int) -> CGImage {
    let u = URL(fileURLWithPath: String(format: "%@/f%04d.jpg", dir, n)) as CFURL
    return CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(u, nil)!, 0, nil)!
}
let first = load(0), W = first.width, H = first.height
let writer = try! AVAssetWriter(outputURL: out, fileType: .mp4)
let input = AVAssetWriterInput(mediaType: .video, outputSettings: [AVVideoCodecKey: AVVideoCodecType.h264, AVVideoWidthKey: W, AVVideoHeightKey: H,
    AVVideoCompressionPropertiesKey: [AVVideoAverageBitRateKey: 9_000_000, AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel, AVVideoMaxKeyFrameIntervalKey: 30]])
input.expectsMediaDataInRealTime = false
let adaptor = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput: input, sourcePixelBufferAttributes: [
    kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32ARGB, kCVPixelBufferWidthKey as String: W, kCVPixelBufferHeightKey as String: H])
writer.add(input); writer.startWriting(); writer.startSession(atSourceTime: .zero)
let cs = CGColorSpace(name: CGColorSpace.sRGB)!
var k = 0
for _ in 0..<loops { for n in 0..<count {
    while !input.isReadyForMoreMediaData { usleep(2000) }
    var pb: CVPixelBuffer?
    CVPixelBufferPoolCreatePixelBuffer(nil, adaptor.pixelBufferPool!, &pb)
    CVPixelBufferLockBaseAddress(pb!, [])
    let ctx = CGContext(data: CVPixelBufferGetBaseAddress(pb!), width: W, height: H, bitsPerComponent: 8, bytesPerRow: CVPixelBufferGetBytesPerRow(pb!), space: cs,
                        bitmapInfo: CGImageAlphaInfo.noneSkipFirst.rawValue)!
    ctx.draw(load(n), in: CGRect(x: 0, y: 0, width: W, height: H))
    CVPixelBufferUnlockBaseAddress(pb!, [])
    adaptor.append(pb!, withPresentationTime: CMTime(value: CMTimeValue(k), timescale: fps)); k += 1
} }
input.markAsFinished()
let sem = DispatchSemaphore(value: 0); writer.finishWriting { sem.signal() }; sem.wait()
print(writer.status == .completed ? "wrote \(out.lastPathComponent) \(W)x\(H) \(k) frames" : "failed: \(String(describing: writer.error))")
