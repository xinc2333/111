import Metal
import Foundation
let device=MTLCreateSystemDefaultDevice()!
let queue=device.makeCommandQueue()!
let source=try String(contentsOfFile:"range.metal", encoding:.utf8)
let library=try device.makeLibrary(source:source,options:nil)
let width=4096, height=384
let heights=device.makeBuffer(length:width*height*4,options:.storageModeShared)!
let result=device.makeBuffer(length:width*height*8,options:.storageModeShared)!
for stage in ["strata","horizon"] {
    let pass=try device.makeComputePipelineState(function:library.makeFunction(name:stage)!)
    let task=queue.makeCommandBuffer()!
    let encoder=task.makeComputeCommandEncoder()!
    encoder.setComputePipelineState(pass)
    encoder.setBuffer(heights,offset:0,index:0)
    if stage=="horizon"{encoder.setBuffer(result,offset:0,index:1)}
    encoder.dispatchThreads(MTLSize(width:width,height:height,depth:1),threadsPerThreadgroup:MTLSize(width:16,height:16,depth:1))
    encoder.endEncoding()
    task.commit()
    task.waitUntilCompleted()
    if let err=task.error{throw err}
    print(device.name,stage,task.gpuEndTime-task.gpuStartTime)
}
try Data(bytes:result.contents(),count:result.length).write(to:URL(fileURLWithPath:"range.f16"))
