import React from 'react';
import {
  AbsoluteFill,
  OffthreadVideo,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

export type Caption = {
  startMs: number;
  endMs: number;
  text: string;
};

export type CaptionedClipProps = {
  videoSrc: string;
  durationSeconds: number;
  brandName: string;
  brandAccent: string;
  captionTextColor: string;
  captionHighlightColor: string;
  captionShadow: string;
  captionBottomPercent: number;
  fontFamily: string;
  captionMaxWords: number;
  title: string;
  score?: number;
  captions: Caption[];
};

export const captionedClipDefaultProps: CaptionedClipProps = {
  videoSrc: 'runs/example.mp4',
  durationSeconds: 30,
  brandName: 'Podcast Edit Pipeline',
  brandAccent: '#ff7a59',
  captionTextColor: '#ffffff',
  captionHighlightColor: '#ffdf6e',
  captionShadow: '0 4px 18px rgba(0,0,0,0.75)',
  captionBottomPercent: 14,
  fontFamily: 'Inter, Arial, sans-serif',
  captionMaxWords: 9,
  title: 'Captioned clip',
  captions: [],
};

const chunkWords = (text: string, maxWords: number): string[] => {
  const tokens = text.trim().split(/\s+/).filter(Boolean);
  if (tokens.length === 0) {
    return [];
  }

  const pages: string[] = [];
  for (let index = 0; index < tokens.length; index += maxWords) {
    pages.push(tokens.slice(index, index + maxWords).join(' '));
  }
  return pages;
};

const currentCaptionPage = (caption: Caption, currentMs: number, maxWords: number): string => {
  const pages = chunkWords(caption.text, maxWords);
  if (pages.length <= 1) {
    return pages[0] || caption.text;
  }

  const duration = Math.max(1, caption.endMs - caption.startMs);
  const progress = Math.min(0.999, Math.max(0, (currentMs - caption.startMs) / duration));
  const pageIndex = Math.floor(progress * pages.length);
  return pages[pageIndex] || pages[0];
};

export const CaptionedClip: React.FC<CaptionedClipProps> = ({
  videoSrc,
  brandName,
  brandAccent,
  captionTextColor,
  captionHighlightColor,
  captionShadow,
  captionBottomPercent,
  fontFamily,
  captionMaxWords,
  title,
  score,
  captions,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const currentMs = (frame / fps) * 1000;
  const activeCaption = captions.find(
    (caption) => currentMs >= caption.startMs && currentMs <= caption.endMs,
  );
  const captionText = activeCaption
    ? currentCaptionPage(activeCaption, currentMs, captionMaxWords)
    : '';

  return (
    <AbsoluteFill style={{backgroundColor: '#05070a', fontFamily}}>
      <OffthreadVideo
        src={staticFile(videoSrc)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
        }}
      />

      <AbsoluteFill
        style={{
          background:
            'linear-gradient(180deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 28%, rgba(0,0,0,0) 58%, rgba(0,0,0,0.72) 100%)',
        }}
      />

      <div
        style={{
          position: 'absolute',
          top: 54,
          left: 54,
          right: 54,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          color: '#ffffff',
          textShadow: '0 2px 12px rgba(0,0,0,0.65)',
          letterSpacing: 0,
        }}
      >
        <div style={{fontSize: 30, fontWeight: 800, textTransform: 'uppercase'}}>
          {brandName}
        </div>
        {typeof score === 'number' ? (
          <div
            style={{
              border: `3px solid ${brandAccent}`,
              borderRadius: 999,
              padding: '8px 18px',
              fontSize: 24,
              fontWeight: 800,
            }}
          >
            {Math.round(score)}
          </div>
        ) : null}
      </div>

      <div
        style={{
          position: 'absolute',
          left: 64,
          right: 64,
          bottom: `${captionBottomPercent}%`,
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          gap: 18,
        }}
      >
        {captionText ? (
          <div
            style={{
              color: captionTextColor,
              fontSize: 68,
              lineHeight: 1.04,
              fontWeight: 900,
              textAlign: 'center',
              textShadow: captionShadow,
              textTransform: 'uppercase',
              letterSpacing: 0,
              maxWidth: 940,
            }}
          >
            {captionText.split(' ').map((word, index, list) => {
              const isLast = index === list.length - 1;
              return (
                <React.Fragment key={`${word}-${index}`}>
                  <span style={{color: isLast ? captionHighlightColor : captionTextColor}}>
                    {word}
                  </span>
                  {index < list.length - 1 ? ' ' : ''}
                </React.Fragment>
              );
            })}
          </div>
        ) : null}

        <div
          style={{
            color: '#ffffff',
            backgroundColor: 'rgba(0,0,0,0.62)',
            border: `2px solid ${brandAccent}`,
            borderRadius: 999,
            padding: '10px 20px',
            fontSize: 24,
            fontWeight: 800,
            maxWidth: 900,
            overflow: 'hidden',
            textOverflow: 'ellipsis',
            whiteSpace: 'nowrap',
            textTransform: 'uppercase',
            letterSpacing: 0,
          }}
        >
          {title}
        </div>
      </div>
    </AbsoluteFill>
  );
};

