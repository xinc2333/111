    if(rd.z>.43&&rd.y>.0&&rd.y<.53){
        vec2 screen=rd.xy/rd.z;
        // Independent wing beats, short glides, bank and shoulder lift.
        // The thin primary feathers sweep back from the carpal joint.
        for(int j=0;j<9;j++){
            float q=float(j);
            float phase=hash2(vec2(q,2.63));
            float scale=hash2(vec2(q,1.));
            float beat=clockS*(7.5+phase*4.9)+q*2.84;
            float glide=smoothstep(-.49,.33,sin(1.72*clockS+phase*15.));
            float heave=mix(-.04+.16*phase,sin(beat)*.42,glide);
            vec2 loc=vec2(-.661+.169*clockS-q*.056,.134+.04*sin(clockS*.84+q)+.047*cos(8.*q)+.008*q);
            loc+=vec2(.028*cos(phase*18.+clockS*.637),.016*sin(phase*27.+clockS*.72)+.003*heave);
            float w=.009+.022*scale;
            vec2 u=(screen-loc)/w;
            if(max(abs(u.x),abs(u.y))>1.47)continue;
            float bank=.272*sin(clockS*.912+phase*4.31)+.163*cos(q*1.77);
            u=rot2(bank)*u;
            float s=abs(u.x)*(1.+.183*sign(u.x)*cos(q*4.1+clockS*.79));
            float flex=.105*sin(4.9*s)-.067*s+.419*s*heave;
            flex+=.223*s*s*glide*sin(beat-.952);
            float feather=.063*pow(max(0.,1.-s),.64)+.015*shine(s-.53,.166);
            float aa=clamp(.00092/w,.022,.091);
            float wing=(1.-smoothstep(feather-aa,feather+aa,abs(u.y-flex)))*(1.-smoothstep(.74,1.,s));
            float breast=1.-smoothstep(.7,1.3,length((u+vec2(-.023,.011))*vec2(5.8,10.1)));
            float neck=1.-smoothstep(.58,1.34,length((u-vec2(.136,.066))*vec2(10.,17.)));
            float bird=max(wing,max(breast,neck));
            vec3 shade=mix(vec3(.298,.18,.117),vec3(.055,.044,.037),.25+.69*scale);
            sky=mix(sky,shade,bird*(.785+.192*scale));
        }
    }
