<template>
    <div>
        <div class="header">
            个人信息
        </div>
        <div class="body" style="margin-left: 100px">
            <el-form ref="form" :model="form" label-width="20%" id="selectForm">
                <el-form-item label="用户名：" prop="dispatcher_id">
                    <span>{{ form.account_name }}</span>
                    <!-- <el-input v-model="form.user_name"></el-input> -->
                </el-form-item>
                <el-form-item label="用户ID：" prop="dispatcher_name">
                    <span>{{ form.account_id }}</span>
                    <!-- <el-input v-model="form.real_name"></el-input> -->
                </el-form-item>
                <el-form-item label="年龄：" prop="dispatcher_phone">
                    <span>{{ form.age }}</span>
                    <!-- <el-input v-model="form.age"></el-input> -->
                </el-form-item>
                <el-form-item label="性别：" prop="dispatcher_phone">
                    <span>{{ form.sex }}</span>
                    <!-- <el-input v-model="form.sex"></el-input> -->
                </el-form-item>
                <el-form-item label="电话：" prop="dispatcher_phone">
                    <span>{{ form.phone_number }}</span>
                    <!-- <el-input v-model="form.phone"></el-input> -->
                </el-form-item>
                <el-form-item label="会员等级：" prop="dispatcher_phone">
                    <span>{{ form.account_level }}</span>
                    <!-- <el-input v-model="form.phone"></el-input> -->
                </el-form-item>
                <el-form-item label="账号类型：" prop="dispatcher_phone">
                    <span>{{ form.account_type }}</span>
                    <!-- <el-input v-model="form.phone"></el-input> -->
                </el-form-item>
                <el-form-item label="邮箱：" prop="dispatcher_phone">
                    <span>{{ form.mail }}</span>
                    <el-input v-model="form.mail"></el-input>
                </el-form-item>
            </el-form>
        </div>
    </div>
</template>

<script>
export default {
    created() {
        this.getdata()
    },
    data() {
        return {
            form: {
                account_name: '',
                sex: '',
                age: '',
                mail: '',
                phone_number: '',
                user_name: '',
                account_level: '',
                account_type: '',
                account_id: '',
            }
        }
    },
    methods: {
        getdata() {
            this.$axios.get("/api/user/act_ctr").then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.form.age = res.data.data.age;
                    this.form.mail = res.data.data.mail;
                    this.form.phone_number = res.data.data.phone_number;
                    this.form.account_name = res.data.data.account_name;
                    this.form.account_type = res.data.data.account_type;
                    this.form.user_name = res.data.data.user_name;
                    this.form.account_level = res.data.data.account_level;
                    this.form.account_id = res.data.data.account_id;
                }
            })
        }
    },
}
</script>

<style scoped>
.header {
    width: 100%;
    height: 10%;
    text-align: center;
    line-height: 64px;
    font-size: 20px;
    font-weight: 800;
    border-bottom: 1px solid #e3e3e3;
}

.body {
    width: 40%;
    /* margin: auto; */
    margin-top: 30px;
    margin-left: 30px;

}

#selectForm>>>.el-form-item__label {
    font-size: 18px;
}

span {
    font-size: 18px;
}
</style>