import { Composition } from "remotion";
import { TEST_FILM_FRAMES, TestFilm } from "./films/test/TestFilm";
import { PixelFilm } from "./films/styles/PixelFilm";
import { HoseFilm } from "./films/styles/HoseFilm";
import { ChalkFilm } from "./films/styles/ChalkFilm";
import { PaperFilm } from "./films/styles/PaperFilm";
import { BlueprintFilm } from "./films/styles/BlueprintFilm";
import { FarFilm } from "./films/far/FarFilm";
import { TOTAL as FAR_FRAMES } from "./films/far/timeline";
import { AgainFilm, AGAIN_FRAMES } from "./films/again/AgainFilm";
import { StayedC, STAYED_FRAMES } from "./films/stayed/StayedC";
import { FarToonFilm } from "./films/far/FarToonFilm";
import { WemmbuFilm } from "./films/wemmbu/WemmbuFilm";
import { WemmbuAvatar } from "./films/wemmbu/Avatar";
import { TOTAL as WEMMBU_FRAMES } from "./films/wemmbu/timeline";
import { PaperAvatar } from "./films/avatar/PaperAvatar";
import { EmberAvatar } from "./films/avatar/EmberAvatar";
import { THUMB_H, THUMB_W, ThumbFar, ThumbTurn, ThumbYears } from "./films/far/Thumbnails";
import { DisciplineThumb } from "./films/discipline/Thumb";
import { LAVA_FPS, LAVA_FRAMES, LavaShort } from "./films/lava/LavaShort";
import { LavaThumb } from "./films/lava/Thumb";
import { ICE_FPS, ICE_FRAMES, IceShort } from "./films/ice/IceShort";
import { IceThumb } from "./films/ice/Thumb";
import { QcSheet as DisciplineQc } from "./films/discipline/QcSheet";
import { DISCIPLINE_FPS, DISCIPLINE_FRAMES, DisciplineShort } from "./films/discipline/DisciplineShort";

import { BrickmindAvatar } from "./films/brand/BrickmindAvatar";
import { MindTalesAvatar } from "./films/brand/MindTalesAvatar";
import { WallShort, WALL_FRAMES, WALL_FPS } from "./films/wall/WallShort";
import { BoulderShort, BOULDER_FRAMES, BOULDER_FPS } from "./films/boulder/BoulderShort";
import { BoulderThumb } from "./films/boulder/Thumb";
import { FloodShort, FLOOD_FRAMES } from "./films/flood/FloodShort";
import { StairsShort, STAIRS_FRAMES } from "./films/stairs/StairsShort";
import { CliffShort, CLIFF_FRAMES } from "./films/cliff/CliffShort";
import { BridgeShort, BRIDGE_FRAMES } from "./films/bridge/BridgeShort";
import { TrapShort, TRAP_FRAMES } from "./films/trap/TrapShort";
import { LifeFilm, LIFE_FRAMES } from "./films/life/LifeFilm";
import { LifeThumb } from "./films/life/LifeThumb";
import { OnePctShort, ONEPCT_SHORT_FRAMES } from "./films/onepct-short/OnePctShort";
import { OnePctThumb } from "./films/onepct/OnePctThumb";
import { OnePct, ONEPCT_FRAMES } from "./films/onepct/OnePct";
import { SandShort, SAND_FRAMES } from "./films/sand/SandShort";
import { FriendsShort, FRIENDS_FRAMES } from "./films/friends/FriendsShort";
import { LiesFilm, LIES_FRAMES } from "./films/lies/LiesFilm";
import { Cover } from "./films/kit/Cover";
import { LiesThumb } from "./films/lies/LiesThumb";
import { Thumb, ThumbProps } from "./studio/Thumb";
import sh2thumbs from "./films/shadow2/thumbs.json";
import { Shadow2Short, SHADOW2_FRAMES } from "./films/shadow2/Shadow2Short";
import { Blocky3Test, blocky3TestMeta } from "./films/blocky3-test/Blocky3Test";
import { StrengthShort, STRENGTH_FRAMES } from "./films/strength/StrengthShort";
import { Auto12232Short, AUTO12232_FRAMES } from "./films/auto12232/Auto12232Short";
import { Auto12242Short, AUTO12242_FRAMES } from "./films/auto12242/Auto12242Short";
import { Auto12243Short, AUTO12243_FRAMES } from "./films/auto12243/Auto12243Short";
import { Auto1225Short, AUTO1225_FRAMES } from "./films/auto1225/Auto1225Short";
import { Auto12252Short, AUTO12252_FRAMES } from "./films/auto12252/Auto12252Short";
import { Friend2Short, FRIEND2_FRAMES } from "./films/friend2/Friend2Short";
import { EverythingShort,EVERYTHING_FRAMES } from "./films/everything/EverythingShort";
import { Everything2Short,EVERYTHING2_FRAMES } from "./films/everything2/Everything2Short";
import { FallupFilm,FALLUP_FRAMES } from "./films/fallup/FallupFilm";
import { UnderbedShort, UNDERBED_FRAMES } from "./films/underbed/UnderbedShort";
import { BlockyTest, BLOCKYTEST_FRAMES } from "./films/blockytest/BlockyTest";
import { BlockyClassic, BLOCKYCLASSIC_FRAMES } from "./films/blockyclassic/BlockyClassic";
import { BlockyClassicW, BLOCKYCLASSICW_FRAMES } from "./films/blockyclassicw/BlockyClassicW";
import { ZzStickTall, ZZSTICKTALL_FRAMES } from "./films/zzsticktall/Overlay";
import { ZzStickWide, ZZSTICKWIDE_FRAMES } from "./films/zzstickwide/Overlay";
import { ZzStickRun, ZZSTICKRUN_FRAMES } from "./films/zzstickrun/Overlay";
import { BlankShort, BLANK_FRAMES, Blank60Short, BLANK60_FRAMES } from "./films/blank/BlankShort";
import { PalsShort, PALS_FRAMES } from "./films/pals/PalsShort";
import { FreezerShort, FREEZER_FRAMES } from "./films/freezer/FreezerShort";
import { FallsShort, FALLS_FRAMES } from "./films/life-falls/FallsShort";
import { PenaltyShort, PENALTY_FRAMES } from "./films/penalty/PenaltyShort";
import { LifePromo, PROMO_FRAMES } from "./films/life-promo/LifePromo";
import { KitThumb } from "./films/kit/Thumb";
import { GateShort, GATE_FRAMES } from "./films/gate/GateShort";
import { CharTest, CHAR_TEST_FRAMES } from "./three/CharTest";
import { ThreeDemo, THREE_DEMO_FRAMES } from "./three/ThreeDemo";
import { Auto1228Short, AUTO1228_FRAMES } from "./films/auto1228/Auto1228Short";
import { Auto12284Short, AUTO12284_FRAMES } from "./films/auto12284/Auto12284Short";

const common = { durationInFrames: TEST_FILM_FRAMES, fps: 30, width: 1920, height: 1080 } as const;

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="Stayed-C" component={StayedC} {...common} durationInFrames={STAYED_FRAMES} />
      <Composition id="TestFilm" component={TestFilm} {...common} />
      <Composition id="Style-Pixel" component={PixelFilm} {...common} />
      <Composition id="Style-Hose" component={HoseFilm} {...common} />
      <Composition id="Style-Chalk" component={ChalkFilm} {...common} />
      <Composition id="Style-Paper" component={PaperFilm} {...common} />
      <Composition id="Style-Blueprint" component={BlueprintFilm} {...common} />
      <Composition id="Far" component={FarFilm} durationInFrames={FAR_FRAMES} fps={30} width={1920} height={1080} />
      <Composition id="Again" component={AgainFilm} durationInFrames={AGAIN_FRAMES} fps={30} width={1920} height={1080} />
      <Composition id="Far-Toon" component={FarToonFilm} durationInFrames={FAR_FRAMES} fps={30} width={1920} height={1080} />
      <Composition id="Wemmbu" component={WemmbuFilm} durationInFrames={WEMMBU_FRAMES} fps={30} width={1920} height={1080} />
      <Composition id="Wemmbu-Avatar" component={WemmbuAvatar} durationInFrames={1} fps={30} width={1920} height={1080} />
      <Composition id="Paper-Avatar" component={PaperAvatar} durationInFrames={1} fps={30} width={1920} height={1080} />
      <Composition id="Ember-Avatar" component={EmberAvatar} durationInFrames={1} fps={30} width={1920} height={1080} />
      <Composition id="Far-Thumb-1" component={ThumbFar} durationInFrames={1} fps={30} width={THUMB_W} height={THUMB_H} />
      <Composition id="Far-Thumb-2" component={ThumbYears} durationInFrames={1} fps={30} width={THUMB_W} height={THUMB_H} />
      <Composition id="Far-Thumb-3" component={ThumbTurn} durationInFrames={1} fps={30} width={THUMB_W} height={THUMB_H} />
      <Composition id="Discipline-Adapts" component={DisciplineShort} durationInFrames={DISCIPLINE_FRAMES} fps={DISCIPLINE_FPS} width={1080} height={1920} />
      <Composition id="Lava-Survival" component={LavaShort} durationInFrames={LAVA_FRAMES} fps={LAVA_FPS} width={1080} height={1920} />
      <Composition id="Lava-Thumb" component={LavaThumb} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "lava/thumb-a.png", variant: 0 }} />
      <Composition id="Ice-Survival" component={IceShort} durationInFrames={ICE_FRAMES} fps={ICE_FPS} width={1080} height={1920} />
      <Composition id="Ice-Thumb" component={IceThumb} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "ice/thumb-a.png", variant: 0 }} />
      <Composition id="Discipline-Thumb" component={DisciplineThumb} durationInFrames={1} fps={60} width={1080} height={1920} defaultProps={{ variant: 0 }} />
      <Composition id="Three-Demo" component={ThreeDemo} durationInFrames={THREE_DEMO_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Char-Test" component={CharTest} durationInFrames={CHAR_TEST_FRAMES} fps={30} width={1920} height={1080} />
      <Composition id="Brickmind-Avatar" component={BrickmindAvatar} durationInFrames={1} fps={30} width={1600} height={1600} defaultProps={{ text: true }} />
      <Composition id="MindTales-Avatar" component={MindTalesAvatar} durationInFrames={1} fps={30} width={1600} height={1600} defaultProps={{ text: true }} />
      <Composition id="MindTales-Avatar-NoText" component={MindTalesAvatar} durationInFrames={1} fps={30} width={1600} height={1600} defaultProps={{ text: false }} />
      <Composition id="Wall-Short" component={WallShort} durationInFrames={WALL_FRAMES} fps={WALL_FPS} width={1080} height={1920} />
      <Composition id="Boulder-Short" component={BoulderShort} durationInFrames={BOULDER_FRAMES} fps={BOULDER_FPS} width={1080} height={1920} />
      <Composition id="Boulder-Thumb" component={BoulderThumb} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "boulder/b2100.png", variant: 0 }} />
      <Composition id="Flood-Short" component={FloodShort} durationInFrames={FLOOD_FRAMES} fps={60} width={1080} height={1920} />
      <Composition id="Stairs-Short" component={StairsShort} durationInFrames={STAIRS_FRAMES} fps={60} width={1080} height={1920} />
      <Composition id="Cliff-Short" component={CliffShort} durationInFrames={CLIFF_FRAMES} fps={60} width={1080} height={1920} />
      <Composition id="Bridge-Short" component={BridgeShort} durationInFrames={BRIDGE_FRAMES} fps={60} width={1080} height={1920} />
      <Composition id="Trap-Short" component={TrapShort} durationInFrames={TRAP_FRAMES} fps={60} width={1080} height={1920} />
      <Composition id="Life-Discipline" component={LifeFilm} durationInFrames={LIFE_FRAMES} fps={30} width={1920} height={1080} />
      <Composition id="Life-Promo" component={LifePromo} durationInFrames={PROMO_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="One-Thumb" component={OnePctThumb} durationInFrames={1} fps={30} width={1280} height={720} />
      <Composition id="One-Short" component={OnePctShort} durationInFrames={ONEPCT_SHORT_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="One-Percent" component={OnePct} defaultProps={{ score: true, audioOnly: false }} durationInFrames={ONEPCT_FRAMES} fps={30} width={1920} height={1080} />
      <Composition id="Sand-Short" component={SandShort} durationInFrames={SAND_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Friends-Short" component={FriendsShort} durationInFrames={FRIENDS_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Lies-Thumb" component={LiesThumb} durationInFrames={1} fps={30} width={1280} height={720} />
      <Composition id="Lies-Film" component={LiesFilm} defaultProps={{ audioOnly: false }} durationInFrames={LIES_FRAMES} fps={30} width={1920} height={1080} />
      <Composition id="Friends-Cover" component={Cover} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "life/cover-friends.png", scale: 1.12, y: 60, top: [["3 FRIENDS.", "#fffaf0", 170], ["1 CAME BACK.", "#ffe14a", 190]] as [string, string, number][] }} />
      <Composition id="Sand-Cover" component={Cover} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "life/cover-sand.png", bottom: [["ONE OF THEM", "#fffaf0", 120], ["DID NOTHING", "#ffe14a", 170]] as [string, string, number][], bottomY: 1556 }} />
      <Composition id="Blank-Short" component={BlankShort} durationInFrames={BLANK_FRAMES} fps={30} width={1080} height={1920} />
      {sh2thumbs.items.flatMap((q) => [
        <Composition key={q.id} id={`Shadow2-Cover-${q.id}`} component={Thumb} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={q.tall as unknown as ThumbProps} />,
        <Composition key={q.id + "w"} id={`Shadow2-Wide-${q.id}`} component={Thumb} durationInFrames={1} fps={30} width={1280} height={720} defaultProps={q.wide as unknown as ThumbProps} />,
      ])}
      <Composition id="Shadow2-Short" component={Shadow2Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((SHADOW2_FRAMES * fps) / 30) }; }} durationInFrames={SHADOW2_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Blockytest-Short" component={BlockyTest} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((BLOCKYTEST_FRAMES * fps) / 30) }; }} durationInFrames={BLOCKYTEST_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Blockyclassic-Short" component={BlockyClassic} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((BLOCKYCLASSIC_FRAMES * fps) / 30) }; }} durationInFrames={BLOCKYCLASSIC_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Blockyclassic-Wide" component={BlockyClassicW} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((BLOCKYCLASSICW_FRAMES * fps) / 30) }; }} durationInFrames={BLOCKYCLASSICW_FRAMES * 2} fps={60} width={1920} height={1080} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Zzsticktall-Short" component={ZzStickTall} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((ZZSTICKTALL_FRAMES * fps) / 30) }; }} durationInFrames={ZZSTICKTALL_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Zzstickrun-Short" component={ZzStickRun} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((ZZSTICKRUN_FRAMES * fps) / 30) }; }} durationInFrames={ZZSTICKRUN_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: false, captions: false, fps: 60 }} />
      <Composition id="Zzstickwide-Long" component={ZzStickWide} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((ZZSTICKWIDE_FRAMES * fps) / 30) }; }} durationInFrames={ZZSTICKWIDE_FRAMES * 2} fps={60} width={1920} height={1080} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Underbed-Short" component={UnderbedShort} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((UNDERBED_FRAMES * fps) / 30) }; }} durationInFrames={UNDERBED_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Fallup-Film" component={FallupFilm} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((FALLUP_FRAMES * fps) / 30) }; }} durationInFrames={FALLUP_FRAMES * 2} fps={60} width={1920} height={1080} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Blocky3-Test" component={Blocky3Test} calculateMetadata={blocky3TestMeta} durationInFrames={278} fps={60} width={1080} height={1920} defaultProps={{ shape: "tall" as "tall" | "wide" }} />
      <Composition id="Auto12232-Short" component={Auto12232Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((AUTO12232_FRAMES * fps) / 30) }; }} durationInFrames={AUTO12232_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Auto12242-Short" component={Auto12242Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((AUTO12242_FRAMES * fps) / 30) }; }} durationInFrames={AUTO12242_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Auto1225-Short" component={Auto1225Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((AUTO1225_FRAMES * fps) / 30) }; }} durationInFrames={AUTO1225_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Auto12243-Short" component={Auto12243Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((AUTO12243_FRAMES * fps) / 30) }; }} durationInFrames={AUTO12243_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Auto12252-Short" component={Auto12252Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((AUTO12252_FRAMES * fps) / 30) }; }} durationInFrames={AUTO12252_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Friend2-Short" component={Friend2Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((FRIEND2_FRAMES * fps) / 30) }; }} durationInFrames={FRIEND2_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Everything-Short"component={EverythingShort} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((EVERYTHING_FRAMES * fps) / 30) }; }} durationInFrames={EVERYTHING_FRAMES * 2} fps={60} width={1920} height={1080} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Everything2-Short" component={Everything2Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((EVERYTHING2_FRAMES * fps) / 30) }; }} durationInFrames={EVERYTHING2_FRAMES * 2} fps={60} width={1920} height={1080} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Strength-Short"component={StrengthShort} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((STRENGTH_FRAMES * fps) / 30) }; }} durationInFrames={STRENGTH_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Blank60-Short" component={Blank60Short} durationInFrames={BLANK60_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Blank60-Cover" component={Cover} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "life/cover-blank60.jpg", top: [] as [string, string, number][], bottom: [["WHAT IF SHADOWS", "#fffaf0", 132], ["COULD FIGHT?", "#ffe14a", 200]] as [string, string, number][], bottomY: 1430 }} />
      <Composition id="Blank-Cover" component={Cover} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "life/cover-blank.jpg", top: [] as [string, string, number][], bottom: [["WHAT IF YOU HAD", "#fffaf0", 128], ["NO SHADOW?", "#ffe14a", 216]] as [string, string, number][], bottomY: 1430 }} />
      <Composition id="Pal-Lunch" component={PalsShort} defaultProps={{ film: "lunch" as const }} durationInFrames={PALS_FRAMES.lunch} fps={30} width={1080} height={1920} />
      <Composition id="Pal-Note" component={PalsShort} defaultProps={{ film: "note" as const }} durationInFrames={PALS_FRAMES.note} fps={30} width={1080} height={1920} />
      <Composition id="Pal-Bday" component={PalsShort} defaultProps={{ film: "bday" as const }} durationInFrames={PALS_FRAMES.bday} fps={30} width={1080} height={1920} />
      <Composition id="Pal-Lunch-Cover" component={Cover} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "life/cover-pal-lunch.png", top: [["FAKE FRIEND", "#ff5648", 150], ["OR REAL FRIEND?", "#6dff8c", 128]] as [string, string, number][], topY: 84, bottom: [["YOU DROP", "#fffaf0", 150], ["YOUR LUNCH", "#ffe14a", 180]] as [string, string, number][], bottomY: 1430 }} />
      <Composition id="Pal-Note-Cover" component={Cover} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "life/cover-pal-note.png", top: [["FAKE FRIEND", "#ff5648", 150], ["OR REAL FRIEND?", "#6dff8c", 128]] as [string, string, number][], topY: 84, bottom: [["WHO TELLS YOU?", "#fffaf0", 150]] as [string, string, number][], bottomY: 1430 }} />
      <Composition id="Pal-Bday-Cover" component={Cover} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "life/cover-pal-bday.png", top: [["FAKE FRIEND", "#ff5648", 150], ["OR REAL FRIEND?", "#6dff8c", 128]] as [string, string, number][], topY: 84, bottom: [["NOBODY", "#fffaf0", 150], ["CAME", "#ffe14a", 180]] as [string, string, number][], bottomY: 1430 }} />
      <Composition id="Freezer-Short" component={FreezerShort} durationInFrames={FREEZER_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Falls-Short" component={FallsShort} durationInFrames={FALLS_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Penalty-Short" component={PenaltyShort} durationInFrames={PENALTY_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Life-Thumb" component={LifeThumb} durationInFrames={1} fps={30} width={1280} height={720} defaultProps={{ variant: 0 }} />
      <Composition id="Kit-Thumb" component={KitThumb} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ base: "flood/f1320.png", a: "ONLY 1", b: "GETS OUT", c: "WHICH ARE YOU?", bColor: "#7fd4ff", cColor: "#ffe14a" }} />
      <Composition id="Gate-Short" component={GateShort} durationInFrames={GATE_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="Auto1228-Short" component={Auto1228Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((AUTO1228_FRAMES * fps) / 30) }; }} durationInFrames={AUTO1228_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Auto12284-Short" component={Auto12284Short} calculateMetadata={({ props }) => { const fps = (props as { fps?: number }).fps ?? 60; return { fps, durationInFrames: Math.round((AUTO12284_FRAMES * fps) / 30) }; }} durationInFrames={AUTO12284_FRAMES * 2} fps={60} width={1080} height={1920} defaultProps={{ sound: true, captions: true, fps: 60 }} />
      <Composition id="Discipline-QC" component={DisciplineQc} durationInFrames={1} fps={60} width={1080} height={1470} />
    </>
  );
};
