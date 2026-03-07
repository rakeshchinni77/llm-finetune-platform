import api from "./client"

export const registerUser = async ({ email, password }) => {
  const response = await api.post("/auth/register", {
    email,
    password,
  })

  return response.data
}