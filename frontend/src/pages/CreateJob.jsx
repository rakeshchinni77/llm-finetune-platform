import { useState } from "react"
import DashboardLayout from "@/layouts/DashboardLayout"
import { createJob } from "@/api/jobs"

const CreateJob = () => {

  const [datasetId, setDatasetId] = useState("")
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState("")

  const handleSubmit = async (e) => {
    e.preventDefault()

    if (!datasetId) {
      setMessage("Please enter dataset id")
      return
    }

    setLoading(true)
    setMessage("")

    try {
      await createJob(Number(datasetId))
      setMessage("Training job started")
    } catch (err) {
      setMessage("Job creation failed")
    } finally {
      setLoading(false)
    }
  }

  return (
    <DashboardLayout>

      <h1 className="text-2xl font-bold mb-6">
        Create Training Job
      </h1>

      <form
        onSubmit={handleSubmit}
        className="bg-white p-6 rounded shadow w-96"
      >

        <input
          type="number"
          placeholder="Dataset ID"
          value={datasetId}
          onChange={(e) => setDatasetId(e.target.value)}
          className="border p-2 rounded w-full mb-4"
        />

        <button
          type="submit"
          className="bg-black text-white px-4 py-2 rounded"
        >
          {loading ? "Starting..." : "Start Training"}
        </button>

        {message && (
          <p className="mt-4 text-sm">
            {message}
          </p>
        )}

      </form>

    </DashboardLayout>
  )
}

export default CreateJob