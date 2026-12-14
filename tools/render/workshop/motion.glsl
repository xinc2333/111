float mc3(float lo,float hi,float at){
    float progress=clamp((at-lo)/(hi-lo),0.,1.);
    return progress<.5?4.*progress*progress*progress:1.-4.*pow(1.-progress,3.);
}
float strike(float lo,float hi,float at){
    float progress=clamp((at-lo)/(hi-lo),0.,1.);
    return (1.-exp2(-8.*progress))*1.003921569;
}
