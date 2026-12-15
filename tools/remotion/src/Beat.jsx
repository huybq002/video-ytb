import React, {useLayoutEffect, useMemo, useRef} from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {Stage} from './anim.js';

const split = (html) => {
  const css = (html.match(/<style>([\s\S]*?)<\/style>/) || [, ''])[1];
  const body = (html.match(/<body[^>]*>([\s\S]*)<\/body>/) || [, html])[1];
  return {css: css.replace(/body:before/g, '.stage:before').replace(/(^|\})\s*body\{/g, '$1.stage{'), body};
};

export const Beat = (props) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames, width, height} = useVideoConfig();
  const ref = useRef(null);
  const stage = useRef(null);
  const {css, body} = useMemo(() => split(props.html), [props.html]);
  useLayoutEffect(() => {
    if (!stage.current) stage.current = new Stage(ref.current);
    stage.current.update({frame, fps, durationInFrames, width, height, ...props});
  });
  return (
    <AbsoluteFill>
      <style>{css}</style>
      <div ref={ref} className="stage" style={{position: 'absolute', inset: 0}} dangerouslySetInnerHTML={{__html: body}} />
    </AbsoluteFill>
  );
};
