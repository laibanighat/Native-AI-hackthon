/**
 * Root Layout for Next.js App Router
 */

import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Todo App",
  description: "Multi-user todo application with JWT authentication",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
