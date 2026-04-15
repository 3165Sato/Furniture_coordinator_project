import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}"
  ],
  theme: {
    extend: {
      colors: {
        sand: "#f6f1e8",
        ink: "#1f1a17",
        clay: "#8f5b3b",
        moss: "#9caf88"
      },
      boxShadow: {
        card: "0 20px 60px rgba(54, 38, 28, 0.08)"
      }
    }
  },
  plugins: []
};

export default config;
