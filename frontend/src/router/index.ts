import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView
    },
    {
      path: '/collection/:id',
      name: 'collection',
      component: () => import('../views/CollectionView.vue')
    },
    {
      path: '/editor/:collectionId/:configId',
      name: 'editor',
      component: () => import('../views/EditorView.vue')
    }
  ]
})

export default router
