export const metadata = {
  title: "Soccer Matches & Predictions",
  description: "View soccer matches, get predictions, and SMS notifications"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: 'system-ui, sans-serif', margin: 0 }}>
        <div style={{ maxWidth: 960, margin: '0 auto', padding: 16 }}>
          <h1>Soccer Matches & Predictions</h1>
          {children}
        </div>
      </body>
    </html>
  );
}


