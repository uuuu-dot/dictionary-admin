import { createRouter, createWebHistory } from 'vue-router'
import Layout from '@/layouts/Layout.vue'
import DictionaryManagement from '@/views/DictionaryManagement.vue'

const routes = [
  {
    path: '/',
    component: Layout,
    redirect: '/dictionary',
    children: [
      {
        path: 'dictionary',
        name: 'DictionaryManagement',
        component: DictionaryManagement,
        meta: {
          title: '字典管理',
        },
      },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router

