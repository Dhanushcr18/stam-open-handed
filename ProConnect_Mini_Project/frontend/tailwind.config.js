/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx,ts,tsx}'],
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#eef6ff',
          100: '#d9ebff',
          500: '#1d6ce0',
          600: '#0b57d0',
          700: '#0842a0',
          900: '#0a2540',
        },
      },
    },
  },
  plugins: [],
};
