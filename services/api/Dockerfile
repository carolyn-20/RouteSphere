FROM node:20-alpine
WORKDIR /app
COPY services/api/package*.json ./
RUN npm install
COPY services/api/src ./src
EXPOSE 4000
CMD ["npm","start"]
