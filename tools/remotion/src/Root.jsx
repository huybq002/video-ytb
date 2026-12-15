import React from 'react';
import {Composition} from 'remotion';
import {Beat} from './Beat.jsx';

// One composition: a single illustrated beat (HTML from tools/vpipe/scenes.py) brought to life.
export const Root = () => (
  <Composition
    id="Beat"
    component={Beat}
    width={1920}
    height={1080}
    fps={30}
    durationInFrames={90}
    defaultProps={{html: '', preset: 'pop', camera: 'push', seed: 1, hook: false, exit: false, delay: 0.1}}
    calculateMetadata={({props}) => ({
      durationInFrames: props.frames || 90,
      width: props.width || 1920,
      height: props.height || 1080,
      fps: props.fps || 30,
    })}
  />
);
