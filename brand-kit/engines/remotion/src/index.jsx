import {registerRoot,Composition,useCurrentFrame,interpolate,AbsoluteFill} from 'remotion';import React from 'react';
const Hello=()=>{const f=useCurrentFrame();return <AbsoluteFill style={{background:'#C8102E',justifyContent:'center',alignItems:'center'}}><div style={{color:'#fff',fontSize:120,fontWeight:900,opacity:interpolate(f,[0,20],[0,1])}}>كارانتيم</div></AbsoluteFill>};
const Root=()=> <Composition id="Hello" component={Hello} durationInFrames={60} fps={30} width={1080} height={1920}/>;
registerRoot(Root);
