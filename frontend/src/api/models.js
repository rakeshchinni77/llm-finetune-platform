import api from "./client"

export const getModels = async () => {
  const response = await api.get("/models")
  return response.data
}

export const deleteModel = async (modelId) => {
  const response = await api.delete(`/models/${modelId}`)
  return response.data
}