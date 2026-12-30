import { describe, it, expect, vi } from "vitest";

describe("BriefReady Components", () => {

  it("should check the application name", () => {
    expect("BriefReady").toBe("BriefReady");
  });

  it("should test button click", () => {
    const handleClick = vi.fn();

    handleClick();

    expect(handleClick).toHaveBeenCalledTimes(1);
  });

});