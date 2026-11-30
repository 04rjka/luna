import { requireUser } from "@/lib/dal"
import { Sidebar1 } from "@/components/sidebar1"   // adjust to your path

export default async function DashboardLayout({ children }: { children: React.ReactNode }) {
  await requireUser()
  return <Sidebar1>{children}</Sidebar1>
}