import { describe, expect, it } from "vitest";
import { Notifier } from "./notifier";

describe("Notifier", () => {
  it("delivers events to subscribers until they unsubscribe", () => {
    const seen: number[] = [];
    const n = new Notifier<number>();
    const off = n.subscribe((x) => seen.push(x));
    n.notify(1);
    off();
    n.notify(2);
    expect(seen).toEqual([1]);
  });
});
