import api from "./client"

export const createJob = async (datasetId) => {
  const response = await api.post("/jobs", {
    dataset_id: datasetId,
  })

  return response.data
}

export const getJobs = async () => {
  const response = await api.get("/jobs")
  return response.data
}