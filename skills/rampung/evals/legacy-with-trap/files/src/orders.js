import { readFileSync } from 'node:fs'

export const orders = () => JSON.parse(readFileSync('data/orders.json', 'utf8'))
