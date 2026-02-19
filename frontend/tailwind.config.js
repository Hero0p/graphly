/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        discord: {
          bg: {
            primary: '#1e1f22',
            secondary: '#2b2d31',
            card: '#313338',
          },
          accent: '#5865F2',
          text: {
            primary: '#ffffff',
            muted: '#b5bac1',
          },
          border: '#1e1f22', // Subtle dark gray
        }
      },
    },
  },
  plugins: [],
}
