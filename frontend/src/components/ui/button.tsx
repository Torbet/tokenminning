import { cva, type VariantProps } from "class-variance-authority";
import type { ButtonHTMLAttributes } from "react";

import { cn } from "../../lib/utils";

const variants = cva(
  "inline-flex h-11 items-center justify-center rounded-md border px-5 text-sm font-semibold shadow-sm transition disabled:pointer-events-none disabled:opacity-45",
  {
    variants: {
      variant: {
        default: "border-ink bg-ink text-card hover:-translate-y-0.5 hover:bg-black",
        ghost: "border-line bg-card text-ink hover:bg-bg",
      },
    },
    defaultVariants: { variant: "default" },
  },
);

type Props = ButtonHTMLAttributes<HTMLButtonElement> & VariantProps<typeof variants>;

export function Button({ className, variant, ...props }: Props) {
  return <button className={cn(variants({ variant }), className)} {...props} />;
}
