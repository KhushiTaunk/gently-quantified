// speech segments from the audio envelope. usage: env <video> [gapSec=0.25]
import Foundation; import AVFoundation
let a = CommandLine.arguments; let asset = AVURLAsset(url: URL(fileURLWithPath: a[1])); let tr = asset.tracks(withMediaType: .audio)[0]
let gap = a.count > 2 ? Double(a[2])! : 0.25
let rd = try! AVAssetReader(asset: asset); let out = AVAssetReaderTrackOutput(track: tr, outputSettings: [AVFormatIDKey: kAudioFormatLinearPCM, AVLinearPCMBitDepthKey: 16, AVLinearPCMIsFloatKey: false, AVLinearPCMIsBigEndianKey: false, AVLinearPCMIsNonInterleaved: false, AVNumberOfChannelsKey: 1, AVSampleRateKey: 16000])
rd.add(out); rd.startReading(); var s = [Int16]()
while let b = out.copyNextSampleBuffer(), let bb = CMSampleBufferGetDataBuffer(b) { var len = 0; var p: UnsafeMutablePointer<Int8>? = nil; CMBlockBufferGetDataPointer(bb, atOffset: 0, lengthAtOffsetOut: nil, totalLengthOut: &len, dataPointerOut: &p)
  p!.withMemoryRebound(to: Int16.self, capacity: len / 2) { q in s.append(contentsOf: UnsafeBufferPointer(start: q, count: len / 2)) } }
let win = 320; var db = [Double]()
for i in stride(from: 0, to: s.count - win, by: win) { var e = 0.0; for j in 0..<win { let v = Double(s[i + j]) / 32768; e += v * v }; db.append(10 * log10(e / Double(win) + 1e-12)) }
let sorted = db.sorted(), med = sorted[sorted.count / 2], thr = med - 16
var segs = [(Double, Double)](); var st: Double? = nil; var lastOn = 0.0
for (i, d) in db.enumerated() { let t = Double(i) * 0.02; if d > thr { if st == nil { st = t }; lastOn = t } else if let s0 = st, t - lastOn > gap { segs.append((s0, lastOn + 0.02)); st = nil } }
if let s0 = st { segs.append((s0, lastOn + 0.02)) }
print(String(format: "median %.1f thr %.1f", med, thr)); for g in segs where g.1 - g.0 > 0.08 { print(String(format: "%.2f - %.2f", g.0, g.1)) }
