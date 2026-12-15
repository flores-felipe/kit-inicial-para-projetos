FROM node:22-alpine
WORKDIR /app
COPY package.json ./
RUN npm install --omit=dev
COPY servidor.mjs ./
COPY public ./public
USER node
EXPOSE 8080
CMD ["node", "servidor.mjs"]
