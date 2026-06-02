import type { TextareaHTMLAttributes } from "react";

import { cn } from "../../lib/utils";

export function Textarea({ className, ...props }: TextareaHTMLAttributes<HTMLTextAreaElement>) {
  return (
    <textarea
      className={cn(
        "min-h-28 resize-none rounded-md border border-line bg-card p-4 text-base leading-7 outline-none transition placeholder:text-mute focus:border-ink focus:ring-2 focus:ring-gold/30",
        className,
      )}
      {...props}
    />
  );
}
