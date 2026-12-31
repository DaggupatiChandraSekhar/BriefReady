import { describe, it, expect } from "vitest";

import { analysisReducer } from "../state/analysisReducer";

describe("BriefReady Analysis Reducer", () => {

  it("should export analysisReducer", () => {
    expect(analysisReducer).toBeDefined();
  });

  it("should be a function", () => {
    expect(typeof analysisReducer).toBe("function");
  });

  it("should return the same state for unknown actions", () => {
    const state = {
      loading: false,
      error: null,
      result: null,
    } as any;

    const action = {
      type: "UNKNOWN_ACTION",
    } as any;

    const result = analysisReducer(state, action);

    expect(result).toEqual(state);
  });

  it("should not modify the original state", () => {
    const state = {
      loading: false,
      error: null,
      result: null,
    } as any;

    const originalState = { ...state };

    analysisReducer(state, {
      type: "UNKNOWN_ACTION",
    } as any);

    expect(state).toEqual(originalState);
  });

  it("should return a valid state object", () => {
    const state = {
      loading: false,
      error: null,
      result: null,
    } as any;

    const result = analysisReducer(state, {
      type: "UNKNOWN_ACTION",
    } as any);

    expect(result).not.toBeNull();
    expect(typeof result).toBe("object");
  });

});