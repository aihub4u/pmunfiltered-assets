import React from 'react';
import {Composition} from 'remotion';
import {CollegeEp1, SAVE_DUR} from './episodes/CollegeEp1';
import T1 from './data/college-ep1.json';

export const Root: React.FC = () => (
  <>
    <Composition id="CollegeEp1" component={CollegeEp1} durationInFrames={T1.total + SAVE_DUR} fps={30} width={1080} height={1920} />
  </>
);
