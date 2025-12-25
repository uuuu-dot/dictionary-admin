/**
 * 字典管理API
 */
import request from '@/utils/request'

/**
 * 获取字典列表
 * @param {Object} params - 查询参数
 * @returns {Promise}
 */
export function getDictionaryList(params) {
  return request({
    url: '/api/v1/dictionaries/',
    method: 'get',
    params,
  })
}

/**
 * 获取字典详情
 * @param {Number} id - 字典ID
 * @returns {Promise}
 */
export function getDictionaryDetail(id) {
  return request({
    url: `/api/v1/dictionaries/${id}/`,
    method: 'get',
  })
}

/**
 * 创建字典
 * @param {Object} data - 字典数据
 * @returns {Promise}
 */
export function createDictionary(data) {
  return request({
    url: '/api/v1/dictionaries/',
    method: 'post',
    data,
  })
}

/**
 * 更新字典
 * @param {Number} id - 字典ID
 * @param {Object} data - 字典数据
 * @returns {Promise}
 */
export function updateDictionary(id, data) {
  return request({
    url: `/api/v1/dictionaries/${id}/`,
    method: 'put',
    data,
  })
}

/**
 * 部分更新字典
 * @param {Number} id - 字典ID
 * @param {Object} data - 字典数据
 * @returns {Promise}
 */
export function patchDictionary(id, data) {
  return request({
    url: `/api/v1/dictionaries/${id}/`,
    method: 'patch',
    data,
  })
}

/**
 * 删除字典
 * @param {Number} id - 字典ID
 * @returns {Promise}
 */
export function deleteDictionary(id) {
  return request({
    url: `/api/v1/dictionaries/${id}/`,
    method: 'delete',
  })
}

/**
 * 切换字典状态
 * @param {Number} id - 字典ID
 * @returns {Promise}
 */
export function toggleDictionaryStatus(id) {
  return request({
    url: `/api/v1/dictionaries/${id}/toggle_status/`,
    method: 'post',
  })
}

/**
 * 获取字典项列表
 * @param {Object} params - 查询参数
 * @returns {Promise}
 */
export function getDictionaryItemList(params) {
  return request({
    url: '/api/v1/dictionary-items/',
    method: 'get',
    params,
  })
}

/**
 * 创建字典项
 * @param {Object} data - 字典项数据
 * @returns {Promise}
 */
export function createDictionaryItem(data) {
  return request({
    url: '/api/v1/dictionary-items/',
    method: 'post',
    data,
  })
}

/**
 * 更新字典项
 * @param {Number} id - 字典项ID
 * @param {Object} data - 字典项数据
 * @returns {Promise}
 */
export function updateDictionaryItem(id, data) {
  return request({
    url: `/api/v1/dictionary-items/${id}/`,
    method: 'put',
    data,
  })
}

/**
 * 删除字典项
 * @param {Number} id - 字典项ID
 * @returns {Promise}
 */
export function deleteDictionaryItem(id) {
  return request({
    url: `/api/v1/dictionary-items/${id}/`,
    method: 'delete',
  })
}

/**
 * 切换字典项状态
 * @param {Number} id - 字典项ID
 * @returns {Promise}
 */
export function toggleDictionaryItemStatus(id) {
  return request({
    url: `/api/v1/dictionary-items/${id}/toggle_status/`,
    method: 'post',
  })
}

