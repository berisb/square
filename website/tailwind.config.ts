import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        "es-black": "#0d0d0d",
        "es-dark": "#111827",
        "es-gold": "#c9a84c",
        "es-gold-dark": "#b8973e",
        "es-cream": "#f5f0e8",
        "es-stone": "#9e9689",
      },
      fontFamily: {
        cormorant: ['"Cormorant Garamond"', "Georgia", "serif"],
        inter: ["Inter", "system-ui", "sans-serif"],
      },
      letterSpacing: {
        widest: "0.2em",
        "ultra-wide": "0.35em",
      },
    },
  },
  plugins: [],
};

export default config;
