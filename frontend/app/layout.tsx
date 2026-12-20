import type { Metadata } from 'next'; import './globals.css';
export const metadata: Metadata={title:'ClubTab · Event food, organised',description:'A verified event-food workflow concept for college clubs.'};
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="en"><body>{children}</body></html>}
