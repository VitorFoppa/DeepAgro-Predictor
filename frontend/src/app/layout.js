import "./globals.css";

export default function RootLayout({ children }) {
  return (
    <html lang="pt-br">
      <body style={{ backgroundColor: '#0f1115', color: 'white', margin: 0 }}>
        {children}
      </body>
    </html>
  );
}