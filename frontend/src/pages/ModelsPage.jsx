import { useEffect, useState } from "react"
import DashboardLayout from "@/layouts/DashboardLayout"
import { getModels, deleteModel } from "@/api/models"

const ModelsPage = () => {

  const [models, setModels] = useState([])
  const [loading, setLoading] = useState(true)

  const fetchModels = async () => {
    try {
      const data = await getModels()
      setModels(data)
    } catch (err) {
      console.error("Failed to fetch models")
    } finally {
      setLoading(false)
    }
  }

  const handleDelete = async (id) => {
    try {
      await deleteModel(id)
      fetchModels()
    } catch (err) {
      console.error("Delete failed")
    }
  }

  useEffect(() => {
    fetchModels()
  }, [])

  return (
    <DashboardLayout>

      <h1 className="text-2xl font-bold mb-6">
        Trained Models
      </h1>

      {loading ? (
        <p>Loading models...</p>
      ) : (

        <table className="bg-white shadow rounded w-full">

          <thead className="bg-gray-200">

            <tr>
              <th className="p-3 text-left">Model ID</th>
              <th className="p-3 text-left">Base Model</th>
              <th className="p-3 text-left">Dataset</th>
              <th className="p-3 text-left">Created</th>
              <th className="p-3 text-left">Action</th>
            </tr>

          </thead>

          <tbody>

            {models.map((model) => (

              <tr key={model.id} className="border-t">

                <td className="p-3">{model.id}</td>

                <td className="p-3">{model.base_model}</td>

                <td className="p-3">{model.dataset_id}</td>

                <td className="p-3">
                  {new Date(model.created_at).toLocaleString()}
                </td>

                <td className="p-3">

                  <button
                    onClick={() => handleDelete(model.id)}
                    className="bg-red-500 text-white px-3 py-1 rounded"
                  >
                    Delete
                  </button>

                </td>

              </tr>

            ))}

          </tbody>

        </table>

      )}

    </DashboardLayout>
  )
}

export default ModelsPage