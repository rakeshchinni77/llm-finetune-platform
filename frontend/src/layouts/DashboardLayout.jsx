import { Link, useNavigate } from "react-router-dom"
import { useAuth } from "@/hooks/useAuth"

const DashboardLayout = ({ children }) => {
  const { logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate("/login")
  }

  return (
    <div className="flex min-h-screen bg-gray-100">

      {/* Sidebar */}
      <aside className="w-60 bg-black text-white p-6">

        <h1 className="text-xl font-bold mb-8">
          LLM Platform
        </h1>

        <nav className="flex flex-col gap-4">

          <Link to="/dashboard">Dashboard</Link>

          <Link to="/datasets">Upload Dataset</Link>

          <Link to="/jobs">Create Job</Link>

          <Link to="/jobs/monitor">Job Monitoring</Link>

          <Link to="/models">Models</Link>

        </nav>

        <button
          onClick={handleLogout}
          className="mt-10 bg-red-500 px-4 py-2 rounded"
        >
          Logout
        </button>

      </aside>

      {/* Main Content */}
      <div className="flex-1 flex flex-col">

        {/* Top Navbar */}
        <header className="bg-white shadow p-4">
          <h2 className="text-lg font-semibold">
            LLM Fine-Tuning Platform
          </h2>
        </header>

        {/* Page Content */}
        <main className="p-6">
          {children}
        </main>

      </div>

    </div>
  )
}

export default DashboardLayout