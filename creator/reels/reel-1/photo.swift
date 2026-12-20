import AppKit; import CoreImage
// usage: photo <in.heic> <out.jpg> <rot: ccw|none> <cropX> <cropY> <cropW> <cropH> (in rotated full-res px, origin top-left) <outW> <outH> [gainTarget=246] [sat=1.12] [contrast=1.06] [sharp=0.5]
let a = CommandLine.arguments
let ctx = CIContext(options: [.workingColorSpace: NSNull()])
var img = CIImage(contentsOf: URL(fileURLWithPath: a[1]), options: [.applyOrientationProperty: true])!
if a[3] == "ccw" { img = img.oriented(.left) }   // rotate 90 degrees counter-clockwise
img = img.transformed(by: CGAffineTransform(translationX: -img.extent.minX, y: -img.extent.minY))
let W = img.extent.width, H = img.extent.height
let cx = CGFloat(Double(a[4])!), cy = CGFloat(Double(a[5])!), cw = CGFloat(Double(a[6])!), ch = CGFloat(Double(a[7])!)
let ow = Int(a[8])!, oh = Int(a[9])!
let target = a.count > 10 ? Double(a[10])! : 246, sat = a.count > 11 ? Double(a[11])! : 1.12, con = a.count > 12 ? Double(a[12])! : 1.06, sharp = a.count > 13 ? Double(a[13])! : 0.5
if a[2] == "-" { print(Int(W), Int(H)); exit(0) }
var c = img.cropped(to: CGRect(x: cx, y: H - cy - ch, width: cw, height: ch)).transformed(by: CGAffineTransform(translationX: -cx, y: -(H - cy - ch)))
// paper white: 90th percentile of each channel on a small copy, then one gain per channel (keeps colours honest, lifts the dull grey)
let small = c.transformed(by: CGAffineTransform(scaleX: 160 / cw, y: 160 / cw))
let sw = 160, sh = Int(160 * ch / cw); var buf = [UInt8](repeating: 0, count: sw * sh * 4)
ctx.render(small, toBitmap: &buf, rowBytes: sw * 4, bounds: CGRect(x: 0, y: 0, width: sw, height: sh), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
var gains = [CGFloat](); var lows = [Double]()
for k in 0..<3 { var v = [UInt8](); v.reserveCapacity(sw * sh); for i in 0..<(sw * sh) { v.append(buf[i * 4 + k]) }; v.sort()
  let p = Double(v[Int(Double(v.count) * 0.90)]); gains.append(CGFloat(target / max(p, 60))); lows.append(Double(v[Int(Double(v.count) * 0.01)])) }
if ProcessInfo.processInfo.environment["NOGAIN"] != nil { gains = [1, 1, 1] }
if ProcessInfo.processInfo.environment["NEUTRAL"] != nil { let g = gains.min()!; gains = [g, g, g] }
c = c.applyingFilter("CIColorMatrix", parameters: ["inputRVector": CIVector(x: gains[0], y: 0, z: 0, w: 0), "inputGVector": CIVector(x: 0, y: gains[1], z: 0, w: 0), "inputBVector": CIVector(x: 0, y: 0, z: gains[2], w: 0)])
c = c.applyingFilter("CIColorControls", parameters: [kCIInputSaturationKey: sat, kCIInputContrastKey: con, kCIInputBrightnessKey: 0.0])
let s = CGFloat(ow) / cw
c = c.applyingFilter("CILanczosScaleTransform", parameters: [kCIInputScaleKey: s, kCIInputAspectRatioKey: 1.0])
if sharp > 0 { c = c.applyingFilter("CIUnsharpMask", parameters: [kCIInputRadiusKey: 1.6, kCIInputIntensityKey: sharp]) }
let out = ctx.createCGImage(c, from: CGRect(x: 0, y: 0, width: ow, height: oh))!
try! NSBitmapImageRep(cgImage: out).representation(using: .jpeg, properties: [.compressionFactor: 0.93])!.write(to: URL(fileURLWithPath: a[2]))
print(a[2], gains.map { String(format: "%.2f", $0) })
