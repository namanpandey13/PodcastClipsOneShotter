import React from 'react';
import {Composition} from 'remotion';
import {CaptionedClip, captionedClipDefaultProps, type CaptionedClipProps} from './CaptionedClip';

export const Root: React.FC = () => {
  return (
    <Composition
      id="CaptionedClip"
      component={CaptionedClip}
      durationInFrames={1800}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={captionedClipDefaultProps}
      calculateMetadata={({props}) => {
        const typedProps = props as CaptionedClipProps;
        const durationSeconds = typedProps.durationSeconds || 60;
        return {
          durationInFrames: Math.max(1, Math.ceil(durationSeconds * 30)),
        };
      }}
    />
  );
};

