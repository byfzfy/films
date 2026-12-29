import { ThreeCanvas } from "@remotion/three";
import { AbsoluteFill, useVideoConfig } from "remotion";
import { Character, Clip } from "./Character";
import { CameraRig } from "./camera";
import { Ground } from "./env";
import { PostFX } from "./PostFX";

const CLIPS: Clip[] = ["idle", "run", "climb", "tired", "jump", "shock", "doubt", "victory", "loom"];
export const CHAR_TEST_FRAMES = 90;
export const CharTest: React.FC = () => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ background: "#07060e" }}>
      <ThreeCanvas width={width} height={height} shadows camera={{ fov: 40, position: [0, 2, 12], near: 0.1, far: 100 }} gl={{ antialias: true }}>
        <color attach="background" args={["#171028"]} />
        <hemisphereLight args={["#8a7cff", "#2a1a10", 1.1]} />
        <directionalLight position={[4, 8, 6]} intensity={2.4} color="#ffd9b0" castShadow />
        <pointLight position={[-4, 3, 4]} intensity={30} color="#8b5cff" />
        <CameraRig keys={[{ f: 0, pos: [0, 2.6, 13], look: [0, 1.6, 0], fov: 38 }]} />
        <Ground size={60} />
        {CLIPS.map((c, i) => (
          <Character key={c} who="ember" segs={[{ from: 0, clip: c }]} position={[(i - 4) * 1.35, 0, 0]} scale={0.9} />
        ))}
        <Character who="echo" segs={[{ from: 0, clip: "loom" }]} position={[-3, 0, -3]} />
        <PostFX bloom={0.6} />
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
