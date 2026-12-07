import React from 'react';
import {registerRoot, Composition, AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';

const Titulo = ({texto}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const sobe = spring({frame, fps, config: {damping: 200}});
  const opacidade = interpolate(frame, [0, 12], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
      <div style={{color: '#f4efe6', fontSize: 74, fontFamily: 'Segoe UI, Arial', opacity: opacidade, translate: `0px ${(1 - sobe) * 60}px`, textAlign: 'center'}}>{texto}</div>
    </AbsoluteFill>
  );
};

const Peca = () => (
  <AbsoluteFill style={{backgroundColor: '#1f3a34'}}>
    <Sequence durationInFrames={30}><Titulo texto="Café Fictício" /></Sequence>
    <Sequence from={30}><Titulo texto="Teste de ação e cor" /></Sequence>
  </AbsoluteFill>
);

registerRoot(() => <Composition id="Peca" component={Peca} durationInFrames={60} fps={30} width={720} height={1280} />);
