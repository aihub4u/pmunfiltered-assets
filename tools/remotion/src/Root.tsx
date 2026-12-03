import React from 'react';
import {Composition} from 'remotion';
import {CollegeEp1, SAVE_DUR} from './episodes/CollegeEp1';
import T1 from './data/college-ep1.json';
import {CollegeEp2, SAVE_DUR2} from './episodes/CollegeEp2';
import T2 from './data/college-ep2.json';

export const Root: React.FC = () => (
  <>
    <Composition id="CollegeEp1" component={CollegeEp1} durationInFrames={T1.total + SAVE_DUR} fps={30} width={1080} height={1920} />
    <Composition id="CollegeEp2" component={CollegeEp2} durationInFrames={T2.total + SAVE_DUR2} fps={30} width={1080} height={1920} />
  </>
);
