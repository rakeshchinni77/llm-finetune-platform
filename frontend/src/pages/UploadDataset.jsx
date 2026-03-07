import { useState } from "react"
import DashboardLayout from "@/layouts/DashboardLayout"
import { uploadDataset } from "@/api/datasets"

const UploadDataset = () => {

  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState("")

  const handleUpload = async (e) => {
    e.preventDefault()

    if (!file) {
      setMessage("Please select a dataset file")
      return
    }

    setLoading(true)
    setMessage("")

    try {
      await uploadDataset(file)

      setMessage("Dataset uploaded successfully")
      setFile(null)
    } catch (err) {
      setMessage("Upload failed")
    } finally {
      setLoading(false)
    }
  }

  return (
    <DashboardLayout>

      <h1 className="text-2xl font-bold mb-6">
        Upload Dataset
      </h1>

      <form
        onSubmit={handleUpload}
        className="bg-white p-6 rounded shadow w-96"
      >

        <input
          type="file"
          accept=".jsonl"
          onChange={(e) => setFile(e.target.files[0])}
          className="mb-4"
        />

        <button
          type="submit"
          className="bg-black text-white px-4 py-2 rounded"
        >
          {loading ? "Uploading..." : "Upload Dataset"}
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

export default UploadDataset