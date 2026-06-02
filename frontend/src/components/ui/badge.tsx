import type { ReactNode } from "react";

import { cn } from "../../lib/utils";

export function Badge({ children, tone = "plain" }: { children: ReactNode; tone?: "plain" | "good" | "bad" | "gold" }) {
  const tones = {
    plain: "border-line bg-card text-ink",
    good: "border-green/30 bg-green/10 text-green",
    bad: "border-red/30 bg-red/10 text-red",
    gold: "border-gold/40 bg-gold/20 text-ink",
  };
  return <span className={cn("inline-flex rounded-full border px-2.5 py-1 text-xs font-semibold", tones[tone])}>{children}</span>;
}
