/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        soil: {
          50: "#fdf8f0",
          100: "#f5e6cc",
          200: "#e8c99a",
          300: "#d4a96a",
          400: "#b8843a",
          500: "#8b5e1a",
          600: "#6b4512",
          700: "#4d300c",
          800: "#2e1c06",
          900: "#150d02",
        },
        leaf: {
          50: "#f0fdf4",
          100: "#dcfce7",
          200: "#bbf7d0",
          300: "#86efac",
          400: "#4ade80",
          500: "#22c55e",
          600: "#16a34a",
          700: "#15803d",
          800: "#166534",
          900: "#14532d",
        },
      },
    },
  },
  plugins: [],
};
