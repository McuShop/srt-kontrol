import {test} from 'node:test';
import assert from 'node:assert/strict';
import {validate} from '../docs/validator.mjs';
const cases = [
  [
    "valid Turkish",
    "1\n00:00:01,000 --> 00:00:03,000\nİyi günler!",
    null
  ],
  [
    "empty",
    " ",
    "empty"
  ],
  [
    "bad timestamp",
    "1\n00:65:01,000 --> 00:00:03,000\nMerhaba",
    "timestamp"
  ],
  [
    "reversed interval",
    "1\n00:00:04,000 --> 00:00:03,000\nMerhaba",
    "interval"
  ],
  [
    "overlap",
    "1\n00:00:01,000 --> 00:00:04,000\nBir\n\n2\n00:00:03,000 --> 00:00:05,000\nİki",
    "overlap"
  ],
  [
    "wrong sequence",
    "2\n00:00:01,000 --> 00:00:03,000\nMerhaba",
    "sequence"
  ],
  [
    "missing caption",
    "1\n00:00:01,000 --> 00:00:03,000",
    "caption"
  ],
  [
    "BOM and CRLF",
    "﻿1\r\n00:00:01,000 --> 00:00:03,000\r\nÇalışıyor\r\n",
    null
  ],
  [
    "adjacent cues",
    "1\n00:00:01,000 --> 00:00:03,000\nA\n\n2\n00:00:03,000 --> 00:00:05,000\nB",
    null
  ],
  [
    "unsafe hours",
    "1\n999999999999999999999:00:01,000 --> 999999999999999999999:00:03,000\nA",
    "timestamp"
  ]
];
for (const [name,input,expected] of cases) test(name,()=>{const {errors}=validate(input); if(expected===null) assert.deepEqual(errors,[]); else assert.ok(errors.some(e=>e.code===expected));});
