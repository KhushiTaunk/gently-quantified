import Foundation; import AVFoundation
let a = CommandLine.arguments; let asset = AVURLAsset(url: URL(fileURLWithPath: a[1])); let tr = asset.tracks(withMediaType: .audio)[0]
let rd = try! AVAssetReader(asset: asset); let out = AVAssetReaderTrackOutput(track: tr, outputSettings: [AVFormatIDKey: kAudioFormatLinearPCM, AVLinearPCMBitDepthKey: 16, AVLinearPCMIsFloatKey: false, AVLinearPCMIsBigEndianKey: false, AVLinearPCMIsNonInterleaved: false, AVNumberOfChannelsKey: 1, AVSampleRateKey: 16000])
rd.add(out); rd.startReading(); var all = [Int16]()
while let sb = out.copyNextSampleBuffer(), let bb = CMSampleBufferGetDataBuffer(sb) { var len = 0; var p: UnsafeMutablePointer<Int8>? = nil; CMBlockBufferGetDataPointer(bb, atOffset: 0, lengthAtOffsetOut: nil, totalLengthOut: &len, dataPointerOut: &p)
  p!.withMemoryRebound(to: Int16.self, capacity: len / 2) { q in all.append(contentsOf: UnsafeBufferPointer(start: q, count: len / 2)) } }
let t0 = a.count > 2 ? Double(a[2])! : 0, t1 = a.count > 3 ? Double(a[3])! : Double(all.count) / 16000
let seg = all[Int(t0 * 16000)..<min(all.count, Int(t1 * 16000))]
let peak = seg.map { abs(Int($0)) }.max()!; let rms = sqrt(seg.reduce(0.0) { $0 + Double($1) * Double($1) } / Double(seg.count))
// speech-only RMS: windows of 50 ms above a floor
var loud = [Double](); var i = seg.startIndex; while i + 800 <= seg.endIndex { let w = seg[i..<i + 800]; let r = sqrt(w.reduce(0.0) { $0 + Double($1) * Double($1) } / 800); loud.append(r); i += 800 }
let sp = loud.filter { $0 > 300 }; let spr = sqrt(sp.reduce(0.0) { $0 + $1 * $1 } / Double(max(1, sp.count))); let noise = loud.sorted()[loud.count / 20]
print(String(format: "peak %.1f dBFS  rms %.1f dBFS  speech rms %.1f dBFS  noise floor %.1f dBFS  (track %@ ch, %.0f Hz)", 20 * log10(Double(peak) / 32768), 20 * log10(rms / 32768), 20 * log10(spr / 32768), 20 * log10(max(noise, 1) / 32768), "\(tr.formatDescriptions.count)", tr.naturalTimeScale as CVarArg))
