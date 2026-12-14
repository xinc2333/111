// Stage a true 3D illuminated density field. No cross-frame accumulation.
import Foundation
import Metal
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

let fm = FileManager.default
let here = URL(fileURLWithPath: fm.currentDirectoryPath)
let m = MTLCreateSystemDefaultDevice()!
print(m.name)
let q = m.makeCommandQueue()!
let source = try String(contentsOf:here.appendingPathComponent("vapor.metal"), encoding:.utf8)
let lib = try m.makeLibrary(source:source,options:nil)
func shader(_ name: String) throws -> MTLComputePipelineState {
    return try m.makeComputePipelineState(function: lib.makeFunction(name:name)!)
}
let noise = try shader("grains")
let density = try shader("generate")
let light = try shader("lighting")
let camera = try shader("expose")
func image(_ dims: (Int,Int,Int), _ fmt: MTLPixelFormat) -> MTLTexture {
    let desc=MTLTextureDescriptor()
    desc.textureType = .type3D
    desc.pixelFormat = fmt
    desc.storageMode = .private
    desc.usage = [.shaderRead,.shaderWrite]
    (desc.width,desc.height,desc.depth)=dims
    return m.makeTexture(descriptor:desc)!
}
let xy=2560, yy=1440
let volume=(736,536,624)
let grain=image((128,128,128),.rgba8Unorm)
let cloud=image(volume,.rgba16Float)
let lit=image(volume,.rgba16Float)
let raw=m.makeBuffer(length:xy*yy*8,options:.storageModeShared)!
let sum=m.makeBuffer(length:xy*yy*16,options:.storageModePrivate)!
func render(_ pipeline:MTLComputePipelineState,_ buffer:MTLCommandBuffer,_ shape:(Int,Int,Int),
            _ clock:Float,_ textures:[MTLTexture],_ sub:UInt32=0){
    let encoder=buffer.makeComputeCommandEncoder()!
    encoder.setComputePipelineState(pipeline)
    var f=Float(clock)
    encoder.setBytes(&f,length:4,index:0)
    for (index,tex) in textures.enumerated(){encoder.setTexture(tex,index:index)}
    if shape.2==1 {
        var index=sub
        encoder.setBuffer(raw,offset:0,index:1)
        encoder.setBuffer(sum,offset:0,index:2)
        encoder.setBytes(&index,length:4,index:3)
    }
    encoder.dispatchThreads(MTLSizeMake(shape.0,shape.1,shape.2),
                            threadsPerThreadgroup:MTLSizeMake(8,8,1))
    encoder.endEncoding()
}
func emit(_ url:URL) throws {
    let data=Data(bytes:raw.contents(),count:raw.length) as CFData
    let provider=CGDataProvider(data:data)!
    let fmt=CGBitmapInfo(rawValue:CGImageAlphaInfo.premultipliedLast.rawValue | CGBitmapInfo.byteOrder16Little.rawValue)
    let img=CGImage(width:xy,height:yy,bitsPerComponent:16,bitsPerPixel:64,bytesPerRow:8*xy,
                    space:CGColorSpaceCreateDeviceRGB(),bitmapInfo:fmt,provider:provider,
                    decode:nil,shouldInterpolate:false,intent:.defaultIntent)!
    let out=CGImageDestinationCreateWithURL(url as CFURL,UTType.png.identifier as CFString,1,nil)!
    CGImageDestinationAddImage(out,img,nil)
    if !CGImageDestinationFinalize(out) {fatalError("write")}
}
let initial=q.makeCommandBuffer()!
render(noise,initial,(128,128,128),0,[grain])
initial.commit()
initial.waitUntilCompleted()
try fm.createDirectory(atPath:"frames",withIntermediateDirectories:true)
for arg in CommandLine.arguments.dropFirst() {
    let ids=arg.split(separator:":").map{Int($0)!}
    let span=ids.count==1 ? ids[0]..<(ids[0]+1) : ids[0]..<ids[1]
    for f in span {
        let out=here.appendingPathComponent("frames/\(f).png")
        if fm.fileExists(atPath:out.path) { continue }
        try autoreleasepool {
            let t=Date()
            for index in UInt32(0)..<8 {
                let b=q.makeCommandBuffer()!
                let clock=Float(f)+(Float(index)-3.5)*0.0275
                render(density,b,volume,clock,[grain,cloud])
                render(light,b,volume,clock,[grain,cloud,lit])
                render(camera,b,(xy,yy,1),clock,[grain,lit],index)
                b.commit()
                b.waitUntilCompleted()
                if b.status != .completed {fatalError("\(String(describing:b.error))")}
            }
            let r=Date().timeIntervalSince(t)
            let temp=here.appendingPathComponent("frames/\(f).partial.png")
            try emit(temp)
            try fm.moveItem(at:temp,to:out)
            print(String(format:"%d  %.3fs  %.3fs",f,r,Date().timeIntervalSince(t)))
            fflush(stdout)
        }
    }
}
