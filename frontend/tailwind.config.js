/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}"
  ],
  theme: {
    extend: {
      colors: {
        burgundy: "#633D49",
        deepBurgundy: "#302126",
        terracotta: "#A96756",
        ivory: "#F7F4F1",
        stone: "#EAE3DE"
      }
    }
  },
  plugins: []
};