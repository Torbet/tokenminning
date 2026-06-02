import type { Config } from "tailwindcss";

export default {
  darkMode: ["class"],
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        bg: "#f8f0df",
        ink: "#20201d",
        mute: "#716a5e",
        line: "#d9c9ac",
        card: "#fffaf0",
        gold: "#d79d2b",
        green: "#5f8d62",
        red: "#be5a4b",
      },
      fontFamily: {
        sans: ["Inter", "ui-sans-serif", "system-ui", "sans-serif"],
        serif: ["Georgia", "ui-serif", "serif"],
      },
      boxShadow: {
        soft: "0 18px 60px rgb(75 52 18 / 0.12)",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
} satisfies Config;
