import AppKit
// usage: tile <out.jpg> <cols> <thumbW> files...
let a = CommandLine.arguments; let cols = Int(a[2])!, tw = CGFloat(Double(a[3])!)
let files = Array(a.dropFirst(4))
let imgs = files.compactMap { NSImage(contentsOfFile: $0)?.representations.first }
let th = imgs.map { tw * CGFloat($0.pixelsHigh) / CGFloat($0.pixelsWide) }.max()!
let rows = Int(ceil(Double(imgs.count) / Double(cols))); let W = Int(tw) * cols, H = Int(th) * rows
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: W, pixelsHigh: H, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep); NSColor.darkGray.setFill(); NSRect(x: 0, y: 0, width: W, height: H).fill()
for (i, r) in imgs.enumerated() { let h = tw * CGFloat(r.pixelsHigh) / CGFloat(r.pixelsWide)
  let rect = NSRect(x: CGFloat(i % cols) * tw, y: CGFloat(H) - CGFloat(i / cols) * th - h, width: tw - 4, height: h - 4); r.draw(in: rect)
  let name = ((files[i] as NSString).lastPathComponent as NSString).deletingPathExtension
  NSAttributedString(string: " \(name) ", attributes: [.font: NSFont.boldSystemFont(ofSize: 16), .foregroundColor: NSColor.yellow, .backgroundColor: NSColor.black]).draw(at: NSPoint(x: rect.minX + 4, y: rect.maxY - 24)) }
NSGraphicsContext.current = nil
try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.8])!.write(to: URL(fileURLWithPath: a[1]))
