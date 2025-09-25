# frontend/Dockerfile

FROM node:20 as build
WORKDIR /app

# Kopiujemy package.json
COPY frontend-app/package*.json ./

# Instalujemy zależności
RUN npm install

# Kopiujemy resztę kodu
COPY frontend-app/ .

# Budujemy Angulara
RUN npx ng build --configuration production

# Serwujemy przez nginx
FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
