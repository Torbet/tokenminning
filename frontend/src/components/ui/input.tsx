import type { InputHTMLAttributes } from "react";

import { cn } from "../../lib/utils";

export function Input({ className, ...props }: InputHTMLAttributes<HTMLInputElement>) {
  return (
    <input
      className={cn(
        "h-10 rounded-md border border-line bg-card px-3 text-sm outline-none transition placeholder:text-mute focus:border-ink focus:ring-2 focus:ring-gold/30",
        className,
      )}
      {...props}
    />
  );
}
