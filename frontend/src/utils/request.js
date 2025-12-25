/**
 * Axios请求封装
 */
import axios from 'axios'
import { ElMessage, ElMessageBox } from 'element-plus'

// 创建axios实例
const service = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '',
  timeout: 30000,
  withCredentials: true, // 允许携带cookie
})

// 请求拦截器
service.interceptors.request.use(
  (config) => {
    // 可以在这里添加token等
    // const token = localStorage.getItem('token')
    // if (token) {
    //   config.headers.Authorization = `Bearer ${token}`
    // }
    return config
  },
  (error) => {
    console.error('请求错误:', error)
    return Promise.reject(error)
  }
)

// 响应拦截器
service.interceptors.response.use(
  (response) => {
    // DRF 返回的状态码 200-299 都是成功的
    if (response.status >= 200 && response.status < 300) {
      return response.data
    }
    
    // 其他状态码视为错误
    ElMessage({
      message: response.data?.message || response.data?.detail || '请求失败',
      type: 'error',
      duration: 5000,
    })
    return Promise.reject(new Error(response.data?.message || '请求失败'))
  },
  (error) => {
    console.error('响应错误:', error)
    
    let message = '请求失败'
    
    if (error.response) {
      const { status, data } = error.response
      
      switch (status) {
        case 400:
          message = data.detail || data.message || '请求参数错误'
          break
        case 401:
          message = '未授权，请重新登录'
          // 可以在这里处理登录跳转
          break
        case 403:
          message = '拒绝访问'
          break
        case 404:
          message = '请求的资源不存在'
          break
        case 500:
          message = '服务器内部错误'
          break
        default:
          message = data.detail || data.message || `请求失败 (${status})`
      }
    } else if (error.request) {
      message = '网络错误，请检查网络连接'
    }
    
    ElMessage({
      message,
      type: 'error',
      duration: 5000,
    })
    
    return Promise.reject(error)
  }
)

export default service

