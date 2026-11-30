import { redirect } from "next/navigation"
import { getSession } from "@/lib/dal"

export default async function AuthLayout({ children }: { children: React.ReactNode }) {
  if (await getSession()) redirect("/")
  return <>{children}</>
}