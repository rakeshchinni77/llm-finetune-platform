import { useEffect, useState } from "react"
import DashboardLayout from "@/layouts/DashboardLayout"
import { getJobs } from "@/api/jobs"

const JobMonitoring = () => {

  const [jobs, setJobs] = useState([])
  const [loading, setLoading] = useState(true)

  const fetchJobs = async () => {
    try {
      const data = await getJobs()
      setJobs(data)
    } catch (error) {
      console.error("Failed to fetch jobs")
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {

    fetchJobs()

    // Real-time polling every 3 seconds
    const interval = setInterval(() => {
      fetchJobs()
    }, 3000)

    return () => clearInterval(interval)

  }, [])

  const getStatusColor = (status) => {

    if (status === "completed") return "text-green-600"
    if (status === "running") return "text-blue-600"
    if (status === "failed") return "text-red-600"

    return "text-gray-600"
  }

  return (
    <DashboardLayout>

      <h1 className="text-2xl font-bold mb-6">
        Job Monitoring
      </h1>

      {loading ? (
        <p>Loading jobs...</p>
      ) : (

        <table className="bg-white shadow rounded w-full">

          <thead className="bg-gray-200">

            <tr>
              <th className="p-3 text-left">Job ID</th>
              <th className="p-3 text-left">Dataset</th>
              <th className="p-3 text-left">Status</th>
              <th className="p-3 text-left">Created</th>
            </tr>

          </thead>

          <tbody>

            {jobs.map((job) => (

              <tr key={job.id} className="border-t">

                <td className="p-3">{job.id}</td>

                <td className="p-3">{job.dataset_id}</td>

                <td className={`p-3 font-semibold ${getStatusColor(job.status)}`}>
                  {job.status}
                </td>

                <td className="p-3">
                  {new Date(job.created_at).toLocaleString()}
                </td>

              </tr>

            ))}

          </tbody>

        </table>

      )}

    </DashboardLayout>
  )
}

export default JobMonitoring