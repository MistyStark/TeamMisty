import { Img, Audio, staticFile, useCurrentFrame, interpolate, useVideoConfig } from "remotion";

export const MyComposition = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  // 0フレームから終了フレームにかけて、scaleを1から1.1へ補間
  const scale = interpolate(frame, [0, durationInFrames], [1, 1.1], {
    extrapolateRight: "clamp",
  });

  // 緊急感の画面揺れ（最初の20フレーム = 約0.7秒間）
  const shakeIntensity = interpolate(frame, [0, 10, 20], [4, 3, 0], {
    extrapolateRight: "clamp",
    extrapolateLeft: "clamp",
  });
  // フレームごとに異なる揺れの方向（擬似ランダム）
  const shakeX = Math.sin(frame * 37) * shakeIntensity;
  const shakeY = Math.cos(frame * 53) * shakeIntensity;

  return (
    <div
      style={{
        flex: 1,
        backgroundColor: "black",
        position: "relative",
        overflow: "hidden",
        transform: `translate(${shakeX}px, ${shakeY}px)`,
      }}
    >
      {/* 0. 音声：動画開始と同時に再生 */}
      <Audio src={staticFile("news_voice.wav")} />

      {/* 1. 背面：女性画像（ズームアニメーション付き） */}
      <Img
        src={staticFile("bg.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
          transformOrigin: "35% 35%",
        }}
      />

      {/* 2. テレビフレーム（z-index: 1） */}
      <Img
        src={staticFile("tv_frame_transparent.png")}
        style={{
          position: "absolute",
          top: 0,
          left: 0,
          width: "100%",
          height: "100%",
          objectFit: "cover",
          zIndex: 1,
        }}
      />

      {/* 3. 最前面：動くアナログノイズ（z-index: 2） */}
      <svg
        style={{
          position: "absolute",
          top: 0,
          left: 0,
          width: "100%",
          height: "100%",
          opacity: 0.35,
          mixBlendMode: "overlay" as const,
          pointerEvents: "none",
          zIndex: 2,
        }}
      >
        <filter id="noiseFilter">
          <feTurbulence
            type="fractalNoise"
            baseFrequency="0.45"
            numOctaves="4"
            stitchTiles="stitch"
            seed={frame}
          />
        </filter>
        <rect width="100%" height="100%" filter="url(#noiseFilter)" />
      </svg>
    </div>
  );
};
